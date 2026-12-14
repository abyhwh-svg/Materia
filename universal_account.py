import base64
import json
import re
import uuid
from urllib.parse import urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def public_config(project_url):
    if not re.fullmatch(r"https://[a-z0-9]{20}\.supabase\.co", project_url):
        raise ValueError("Invalid project URL")
    with build_opener(NoRedirect()).open(Request("https://intergalactic-motherboard.onrender.com/api/config"), timeout=20) as r:
        cfg = json.loads(r.read(100_000))
    key = cfg["supabase_publishable_key"]
    if cfg["supabase_url"].rstrip("/") != project_url or not isinstance(key, str):
        raise ValueError("Project mismatch")
    if not key.startswith("sb_publishable_"):
        part = key.split(".")[1]
        if json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))).get("role") != "anon":
            raise ValueError("Only public keys permitted")
    return key


def projects(project_url, token, owner, *, platform=None):
    if platform not in (None, "Studio"):
        raise ValueError("Invalid workspace platform")
    owner = str(uuid.UUID(owner))
    key = public_config(project_url)
    params = {"select":"id,user_id,platform,project_name,description,status,updated_at,materials,project_data,estimated_cost,currency", "user_id":"eq."+owner,"order":"updated_at.desc.nullslast","limit":"100"}
    if platform is not None:
        params["platform"] = "eq."+platform
    query = urlencode(params)
    req = Request(project_url+"/rest/v1/user_projects?"+query, headers={"apikey":key,"Authorization":"Bearer "+token,"Accept":"application/json"}, method="GET")
    with build_opener(NoRedirect()).open(req, timeout=25) as r:
        raw = r.read(8_000_001)
    if len(raw)>8_000_000:
        raise ValueError("Response too large")
    result = json.loads(raw)
    if not isinstance(result,list) or any(not isinstance(row,dict) or row.get("user_id")!=owner for row in result):
        raise ValueError("Owner check failed")
    if platform is not None and any(row.get("platform") != platform for row in result):
        raise ValueError("Workspace scope check failed")
    return result

# Optional sign-in must be configured with a dedicated OAuth client for Materia.
# Guest browsing never calls authentication or the private project API.
import os
import logging
import time
from datetime import datetime, timezone, date
from decimal import Decimal, ROUND_HALF_UP
import streamlit as st
import catalog

PROJECT_URL = "https://jrlxluvsmljcpvxuhgfd.supabase.co"
RESEARCH_PLATFORMS = ("Materia", "Studio", "Inventor")
ACCOUNT_MODULE_BUILD = "A7"

def write_research_project(token, owner, payload, existing=None):
    """Write only a new, versioned research workspace or update its own row.
    Legacy projects remain read-only. Use optimistic revision checking.
    """
    owner = str(uuid.UUID(owner))
    key = public_config(PROJECT_URL)
    url = PROJECT_URL + "/rest/v1/user_projects"
    data = dict(payload)
    if existing is None:
        data.update({"user_id": owner, "platform": "Materia", "currency": "USD"})
        method = "POST"
    else:
        if existing.get("user_id") != owner or existing.get("platform") not in RESEARCH_PLATFORMS:
            raise ValueError("Project ownership mismatch")
        if not isinstance(existing.get("project_data"), dict) or existing["project_data"].get("research_workspace_version") != 1:
            raise ValueError("Legacy projects are read-only")
        if not existing.get("updated_at"):
            raise ValueError("Missing revision")
        url += "?" + urlencode({"id": "eq." + str(uuid.UUID(existing["id"])),
                                 "user_id": "eq." + owner,
                                 "updated_at": "eq." + existing["updated_at"]})
        method = "PATCH"
    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    req = Request(url, data=json.dumps(data, allow_nan=False).encode(),
                  headers={"apikey": key, "Authorization": "Bearer " + token,
                           "Content-Type": "application/json", "Prefer": "return=representation"},
                  method=method)
    with build_opener(NoRedirect()).open(req, timeout=25) as response:
        raw = response.read(8_000_001)
    if len(raw) > 8_000_000:
        raise ValueError("Response too large")
    rows = json.loads(raw)
    if not isinstance(rows, list) or len(rows) != 1 or rows[0].get("user_id") != owner:
        raise ValueError("Project update could not be confirmed; refresh before retrying")
    return rows[0]


def material_budget(materials, connections=()):
    def valid(value):
        return isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value <= 1e9
    def money(value):
        return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    subtotal = sum((money(Decimal(str(m["quantity_kg"])) * Decimal(str(m["unit_price_usd_per_kg"])))
                    for m in materials if valid(m.get("quantity_kg")) and valid(m.get("unit_price_usd_per_kg"))), Decimal("0"))
    services = [c for c in connections if isinstance(c, dict) and c.get("include_in_budget") is True
                and c.get("currency") == "USD" and valid(c.get("quoted_cost"))]
    service_total = sum((money(Decimal(str(c["quoted_cost"]))) for c in services), Decimal("0"))
    return {"currency": "USD", "known_material_subtotal": float(subtotal),
            "unpriced_materials": sum(not (valid(m.get("quantity_kg")) and valid(m.get("unit_price_usd_per_kg"))) for m in materials),
            "selected_service_subtotal": float(service_total),
            "excluded_or_unpriced_connections": len(connections) - len(services),
            "known_project_subtotal": float(subtotal + service_total), "complete": False}


def render_material_editor(rows, token, owner):
    st.subheader("Save materials to a research project")
    with st.form("new_shared_research_project"):
        name = st.text_input("New project name", max_chars=160)
        create = st.form_submit_button("Create private project")
        if create and name.strip():
            try:
                write_research_project(token, owner, {"project_name": name.strip(), "materials": [],
                    "project_data": {"research_workspace_version": 1, "connections": [],
                                     "budget": material_budget([])}})
            except HTTPError as exc:
                st.warning(f"Project creation was rejected (HTTP {exc.code}). Check your session before retrying.")
            except (OSError, ValueError, KeyError, TypeError):
                st.warning("Project creation could not be confirmed. Check your projects before retrying.")
            else:
                st.rerun()
    editable = {r["id"]: r for r in rows if isinstance(r.get("project_data"), dict)
                and r["project_data"].get("research_workspace_version") == 1
                and r.get("currency") == "USD" and isinstance(r.get("materials"), list)}
    if not editable:
        st.caption("Create a new shared project to save material selections. Existing records remain unchanged.")
        return
    selected = st.selectbox("Active research project", list(editable), format_func=lambda key: editable[key]["project_name"])
    row = editable[selected]
    design = row["project_data"].get("studio_material_requirements")
    if isinstance(design, dict):
        st.subheader("Studio design requirements")
        st.caption("Saved estimate from the design; quantities and prices may have changed since Studio saved it. Review before purchasing.")
        if design.get("materials"):
            st.dataframe(design["materials"], hide_index=True, use_container_width=True)
        if design.get("unassigned_components"):
            st.warning("Some Studio components still lack material or volume information.")
        st.link_button("Review design in Studio", "https://studio-hosted-preview.onrender.com/")
    assessment = row["project_data"].get("studio_physics_assessment")
    if isinstance(assessment, dict) and assessment.get("schema") == "studio.physics_screen.v1":
        with st.expander("Saved Studio scientific assessment"):
            st.caption("Educational independent calculations for the saved design. Inputs and material properties require verification.")
            st.write("Known mass (kg):", assessment.get("known_mass_kg"))
            st.write("Known weight (N):", assessment.get("known_weight_n"))
            if not assessment.get("mass_complete"): st.warning("Incomplete mass estimate.")
            st.write("Operating conditions:", assessment.get("inputs"))
            for component in assessment.get("components", []):
                st.write(component)
            for note in assessment.get("limitations", []): st.caption(note)
    names = sorted({r[0] for r in catalog.rows})
    name = st.selectbox("Material", names, key="project_material_name")
    pricing = st.radio("Pricing method", ["No price yet", "Manual reference / supplier quote", "Latest published market benchmark"], key="material_price_method")
    benchmark = None
    if pricing == "Latest published market benchmark":
        from market_price_ui import benchmarks
        records, error = benchmarks()
        benchmark = records.get(name)
        if error or not benchmark:
            st.warning("No matching published benchmark available. Choose manual pricing or leave the price unknown.")
        else:
            st.write(f"Monthly benchmark: USD {benchmark['unit_price_usd_per_kg']:,.4f}/kg • {benchmark['price_as_of'][:7]}")
            if benchmark["stale"]: st.warning("Older published observation; confirm current supplier pricing.")
            st.caption(benchmark["price_source"])
    with st.form("save_material_selection"):
        quantity = st.number_input("Required quantity (kg)", min_value=0.001, value=1.0, step=0.1)
        known = pricing == "Manual reference / supplier quote"
        price = st.number_input("Unit price (USD/kg)", min_value=0.0, value=0.0, disabled=not known)
        source = st.text_input("Price source / supplier", max_chars=300, disabled=not known)
        price_date = st.date_input("Price as-of date", value=date.today(), max_value=date.today(), disabled=not known)
        save = st.form_submit_button("Save material to project", disabled=pricing == "Latest published market benchmark" and benchmark is None)
    if save:
        if known and not source.strip():
            st.warning("Enter the source for the quoted or reference price.")
            return
        line = {"material": name, "quantity_kg": quantity, "unit_price_usd_per_kg": price if known else None,
                "price_source": source.strip() if known else None, "price_as_of": price_date.isoformat() if known else None,
                "price_kind": "user_entered_reference_or_quote" if known else "unknown"}
        if pricing == "Latest published market benchmark":
            if not benchmark: return
            line.update(benchmark)
        materials = [m for m in row["materials"] if isinstance(m, dict) and m.get("material") != name] + [line]
        data = dict(row["project_data"])
        budget = dict(data.get("budget") or {})
        budget.update(material_budget(materials, data.get("connections") or []))
        data["budget"] = budget
        try:
            write_research_project(token, owner, {"materials": materials, "project_data": data}, existing=row)
        except (OSError, ValueError, KeyError, TypeError):
            st.warning("Save not confirmed. Refresh the project before retrying.")
        else:
            st.rerun()
    st.caption("Saved prices are dated snapshots; refresh and save explicitly to update a project. Published market benchmarks are not supplier quotes. Unpriced items are excluded from the subtotal.")


def account_setup_status():
    """Return safe status labels only. Never expose credential values."""
    try:
        flag = st.secrets.get("MATERIA_ACCOUNT_ENABLED", os.environ.get("MATERIA_ACCOUNT_ENABLED"))
        auth = st.secrets.get("auth", {})
        required = ("redirect_uri", "cookie_secret", "client_id", "client_secret", "server_metadata_url")
        complete = all(isinstance(auth.get(k), str) and bool(auth.get(k).strip()) and not auth.get(k).startswith(("REPLACE_WITH_", "YOUR_")) for k in required)
        complete = complete and auth.get("redirect_uri") == "https://materia-global.streamlit.app/oauth2callback" and auth.get("server_metadata_url") == PROJECT_URL + "/auth/v1/.well-known/openid-configuration"
        enabled = (isinstance(flag, str) and flag.strip() == "1") or (type(flag) is int and flag == 1)
        flag_state = "missing" if flag is None else ("enabled" if enabled else "not enabled")
        return flag_state, "present" if complete else "incomplete"
    except Exception:
        return "unreadable", "unreadable"

def account_enabled():
    flag, auth = account_setup_status()
    # Explicit disable or malformed configuration must never activate login.
    # Complete, pinned OIDC configuration also supports the missing-flag case.
    return auth == "present" and flag in ("enabled", "missing")

def log_account_setup():
    flag_state, auth_state = account_setup_status()
    logging.getLogger(__name__).warning("Materia account A7: activation=%s; auth fields=%s", flag_state, auth_state)

def render_optional_account():
    _, account = st.columns([3, 1])
    with account:
        if not account_enabled():
            st.link_button("Have an account? Open Motherboard", "https://intergalactic-motherboard.onrender.com/#account")
            flag_state, auth_state = account_setup_status()
            st.caption(f"Direct Materia sign-in is not enabled yet. Public research is available. (A7: activation {flag_state}; auth fields {auth_state})")
            log_account_setup()
            return
        if not st.user.is_logged_in:
            if st.button("Have an account? Log in", key="materia_optional_login"):
                try:
                    st.login()
                except Exception:
                    st.error("Sign-in could not start. Public research remains available.")
            return
        if st.button("Sign out", key="materia_logout"):
            st.logout()
            return
    try:
        owner = str(uuid.UUID(str(st.user.get("sub", ""))))
        identity_exp = float(st.user.get("exp", 0))
        if not identity_exp > time.time():
            raise ValueError("Expired identity")
        token = st.user.tokens["access"]
        if not isinstance(token, str) or not token:
            raise ValueError("Missing access token")
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, OverflowError):
        st.sidebar.warning("Your private project session needs to be renewed. Public research remains available. (A7: session)")
        if st.sidebar.button("Reconnect account", key="materia_reconnect_session"):
            st.login()
        return
    try:
        rows = [row for row in projects(PROJECT_URL, token, owner) if row.get("platform") in RESEARCH_PLATFORMS]
    except HTTPError as exc:
        st.sidebar.warning(f"Private project access could not be verified (A7: HTTP {exc.code}). Public research remains available.")
        if exc.code == 401 and st.sidebar.button("Reconnect account", key="materia_reconnect_api"):
            st.login()
        return
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, OverflowError):
        st.sidebar.warning("Private project service could not be verified. Public research remains available. (A7: connection)")
        if st.sidebar.button("Retry project connection", key="materia_retry_projects"):
            st.rerun()
        return
    with st.sidebar:
        st.header("My research projects")
        st.caption("Private account • Materia, Studio and Inventor")
        if not rows:
            st.caption("No saved research projects.")
        for item in rows:
            with st.expander(str(item.get("project_name") or "Untitled") + " · " + str(item.get("platform") or "")):
                st.write("Status:", str(item.get("status") or "Draft"))
                st.write("Materials:", item.get("materials") or [])
                data = item.get("project_data")
                if isinstance(data, dict):
                    st.write("Connections:", data.get("connections") or [])
                    st.write("Budget:", data.get("budget") or "Not entered")
        render_material_editor(rows, token, owner)
        st.link_button("Open Studio", "https://studio-hosted-preview.onrender.com/")
        st.link_button("Open Inventor", "https://invention-bridge.onrender.com/")
