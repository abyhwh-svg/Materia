"""Readable, allowlisted summaries of private research records."""
import math
import uuid
import json
from urllib.parse import urlsplit
import streamlit as st

def mapping(value):
    return value if isinstance(value, dict) else {}

def records(value):
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []

def label(value, fallback="Not entered"):
    return str(value) if isinstance(value,(str,int,float)) and not isinstance(value,bool) and str(value).strip() else fallback

def num(value, unit=""):
    return f"{value:,.4g}{' '+unit if unit else ''}" if isinstance(value,(int,float)) and not isinstance(value,bool) and math.isfinite(value) else "Not entered"

def money(value, currency="USD"):
    return f"{label(currency,'USD')} {value:,.2f}" if isinstance(value,(int,float)) and not isinstance(value,bool) and math.isfinite(value) else "Quote needed"

def line(title,value):
    st.text(title+": "+value)

def website(value):
    if not isinstance(value,str): return
    try:
        u=urlsplit(value)
        if u.scheme=="https" and u.hostname and not u.username and not u.password:
            # Text only: no user-supplied Markdown or HTML.
            st.text("Website: "+value)
    except ValueError:
        pass

def render_materials(value, heading=True):
    if heading: st.markdown("**Materials**")
    items=records(value)
    if not items:
        names=[v for v in value if isinstance(v,str)] if isinstance(value,list) else []
        for name in names: st.text(name)
        if not names: st.caption("No materials saved yet.")
    for m in items:
        st.text(label(m.get("material"),"Unnamed material"))
        line("Required quantity",num(m.get("quantity_kg"),"kg"))
        price=m.get("unit_price_usd_per_kg")
        line("Unit price",money(price)+" / kg" if price is not None else "Not priced")
        if m.get("price_source"): line("Price source",label(m["price_source"]))
        if m.get("price_as_of"): line("Price date",label(m["price_as_of"]))

def render_connections(value, heading=True):
    if heading: st.markdown("**Connections**")
    items=records(value)
    if not items: st.caption("No contacts saved yet.")
    for c in items:
        st.text(label(c.get("name"),"Unnamed contact"))
        d=mapping(c.get("contact_details"))
        place=", ".join(label(d.get(k),"") for k in ("address","city","region","country") if label(d.get(k),""))
        if place: st.text(place)
        for k,title in (("phone","Phone"),("email","Email")):
            if d.get(k): line(title,label(d[k]))
        website(c.get("url"))
        line("Status",label(c.get("status"),"Saved").replace("_"," ").capitalize())
        if c.get("notes"): line("Private notes",label(c["notes"]))
        st.caption("Confirm provider details and availability directly.")

def render_budget(value, heading=True):
    if heading: st.markdown("**Budget estimate**")
    b=mapping(value)
    if not b: st.caption("No budget entered yet.");return
    for key,title in (("known_material_subtotal","Priced materials"),("selected_service_subtotal","Included services"),("known_project_subtotal","Known subtotal")):
        if key in b: line(title,money(b[key],b.get("currency","USD")))
    for key,title in (("unpriced_materials","Unpriced materials"),("excluded_or_unpriced_connections","Excluded or unpriced contacts")):
        if key in b: line(title,num(b[key]))
    st.caption("Estimate only; unknown costs are excluded.")

def render_requirements(value, heading=True):
    d=mapping(value)
    if not d: return
    if heading: st.markdown("**Studio design requirements**")
    for m in records(d.get("materials")):
        st.text(label(m.get("material"),"Unnamed material"))
        for key,title in (("required_kg","Required"),("planned_kg","Planned"),("additional_kg","Additional")):
            line(title,num(m.get(key),"kg"))
        line("Estimated cost",money(m.get("estimated_required_cost_usd")))
    if d.get("unassigned_components"): st.caption("Some components still need material or volume information.")
    st.caption("Educational estimate, not validated engineering.")

def render_assessment(value, heading=True):
    d=mapping(value)
    if not d: return
    if heading: st.markdown("**Saved scientific assessment**")
    for key,title,unit in (("known_mass_kg","Known mass","kg"),("known_weight_n","Known weight","N"),("pressure_force_n","Pressure force","N"),("magnetic_energy_density_j_m3","Magnetic energy density","J/m³")):
        if key in d: line(title,num(d[key],unit))
    inputs=mapping(d.get("inputs"))
    for key,title,unit in (("gravity","Gravity","m/s²"),("temperature_k","Temperature","K"),("pressure_difference_pa","Pressure difference","Pa"),("magnetic_field_t","Magnetic field","T")):
        if key in inputs: line(title,num(inputs[key],unit))
    for c in records(d.get("components")):
        st.text(label(c.get("component"),"Component")+" — "+label(c.get("material"),"Material unassigned"))
        if c.get("mass_kg") is not None: line("Mass",num(c["mass_kg"],"kg"))
        phase=mapping(c.get("phase_screen"))
        if phase: line("Melting screen","At or above reference melting point" if phase.get("at_or_above_reference_melting_point") else "Below reference melting point")
        quantum=mapping(c.get("quantum_screen"))
        if quantum: line("Critical temperature screen","Below reference temperature" if quantum.get("below_reference_critical_temperature") else "At or above reference temperature")
    if d.get("mass_complete") is False: st.caption("Incomplete mass estimate.")
    st.caption("Educational screening only; not engineering or quantum-device validation.")

def render_quotes(value):
    items=records(value)
    if not items: st.caption("No contacts or quotations saved yet.")
    for c in items:
        st.text(label(c.get("name"),"Unnamed contact"))
        line("Quotation",money(c.get("quoted_cost"),c.get("currency","USD")))
        if c.get("quote_basis"): line("Quote covers",label(c["quote_basis"]))
        if c.get("quoted_cost") is not None:
            line("Included in budget","Yes" if c.get("include_in_budget") is True else "No")

def render_project_summary(row, scope='sidebar'):
    row=mapping(row)
    d=mapping(row.get("project_data"))
    materials=row.get("materials")
    contacts=records(d.get("connections"))
    material_count=len(records(materials))+sum(isinstance(v,str) for v in materials) if isinstance(materials,list) else 0
    quote_count=sum(c.get("quoted_cost") is not None for c in contacts)
    line("Status",label(row.get("status"),"Draft"))
    with st.expander(f"Materials ({material_count})", expanded=False):
        render_materials(materials, heading=False)
    with st.expander(f"Connections ({len(contacts)})", expanded=False):
        render_connections(contacts, heading=False)
    with st.expander(f"Quotations ({quote_count} received)", expanded=False):
        render_quotes(contacts)
    with st.expander("Budget estimate", expanded=False):
        render_budget(d.get("budget"), heading=False)
    assets=records(d.get("studio_assets"))
    with st.expander("Studio"+(f" ({len(assets)} files)" if assets else ""), expanded=False):
        if assets:
            st.markdown("**Original project files**")
            for asset in assets:
                st.text(label(asset.get("name"),"Saved file"))
            st.caption("Original files are preserved privately. Blender files open in Blender; movies can be downloaded.")
        scene=mapping(d.get("studio_scene"))
        if scene.get("schema")=="studio.procedural_scene.v1":
            st.text(label(scene.get("name"),"Saved Studio design"))
            st.caption(str(len(records(scene.get("parts"))))+" components · Editable design")
            st.download_button("Download editable design",json.dumps(scene,indent=2,allow_nan=False),file_name="studio_scene.json",mime="application/json",key="studio_scene_"+scope+"_"+str(row.get("id")))
        else:
            st.caption("No browser-editable design saved yet." if assets else "No Studio design or original files saved yet.")
        try:
            project_id=str(uuid.UUID(str(row.get("id"))))
        except (ValueError,TypeError,AttributeError):
            project_id=None
        if project_id:
            st.link_button("Open project in Studio","https://studio-hosted-preview.onrender.com/?project="+project_id)
            if assets:
                st.link_button("Open original files in Studio","https://studio-hosted-preview.onrender.com/?project="+project_id+"&files=1")
        st.caption("Open Studio to edit or download saved designs.")

    if mapping(d.get("studio_material_requirements")):
        with st.expander("Studio design requirements", expanded=False):
            render_requirements(d.get("studio_material_requirements"), heading=False)
    if mapping(d.get("studio_physics_assessment")):
        with st.expander("Scientific assessment", expanded=False):
            render_assessment(d.get("studio_physics_assessment"), heading=False)
