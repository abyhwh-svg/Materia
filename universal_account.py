import base64
import json
import re
import uuid
from urllib.parse import urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler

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
    params = {"select":"id,user_id,platform,project_name,description,status,updated_at,materials,project_data", "user_id":"eq."+owner,"order":"updated_at.desc.nullslast","limit":"100"}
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
import time
import streamlit as st

PROJECT_URL = "https://jrlxluvsmljcpvxuhgfd.supabase.co"
RESEARCH_PLATFORMS = ("Materia", "Studio", "Inventor")

def render_optional_account():
    _, account = st.columns([3, 1])
    with account:
        if os.environ.get("MATERIA_ACCOUNT_ENABLED") != "1":
            st.caption("Account access is not configured yet. Public research is available.")
            return
        if not st.user.is_logged_in:
            if st.button("Have an account? Log in", key="materia_optional_login"):
                st.login()
            return
        if st.button("Sign out", key="materia_logout"):
            st.logout()
            return
    try:
        owner = str(uuid.UUID(str(st.user.get("sub", ""))))
        if float(st.user.get("exp", 0)) <= time.time():
            raise ValueError("Expired identity")
        token = st.user.tokens["access"]
        if not isinstance(token, str) or not token:
            raise ValueError("Missing access token")
        rows = [row for row in projects(PROJECT_URL, token, owner) if row.get("platform") in RESEARCH_PLATFORMS]
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, OverflowError):
        st.sidebar.warning("Private projects could not be verified. Public research remains available.")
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
        st.link_button("Open Studio", "https://studio-hosted-preview.onrender.com/")
        st.link_button("Open Inventor", "https://invention-bridge.onrender.com/")
