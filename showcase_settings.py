"""Opt-in public concept card; no original design data is published."""
import json
import uuid
from datetime import datetime, timezone
from urllib.parse import urlencode
from urllib.request import Request, build_opener
import streamlit as st

OUTLINES={"spacecraft":"Spacecraft","vehicle":"Vehicle","device":"Device / instrument","structure":"Structure","abstract":"Abstract concept"}

def render_showcase(row,project_url,token,owner,public_config,NoRedirect):
    data=row.get("project_data")
    if row.get("user_id")!=owner or row.get("platform") not in ("Studio","Materia","Inventor") or not isinstance(data,dict) or data.get("research_workspace_version")!=1:return
    pid=str(uuid.UUID(row["id"]))
    existing=data.get("community_showcase")
    existing=existing if isinstance(existing,dict) else {}
    with st.expander("Motherboard community showcase"):
        st.caption("Off by default. Only a generic illustrative outline, public title and optional chosen name are shown. Original files, dimensions, materials, costs and account details remain private.")
        with st.form("community_showcase_"+pid):
            enabled=st.checkbox("Show my concept on Motherboard",value=existing.get("enabled") is True)
            title=st.text_input("Public concept name",value=str(existing.get("title") or "")[:80],max_chars=80)
            outline=st.selectbox("Generic outline",list(OUTLINES),index=list(OUTLINES).index(existing.get("outline")) if existing.get("outline") in OUTLINES else 0,format_func=OUTLINES.get)
            credit=st.checkbox("Display creator credit",value=existing.get("credit") is True)
            display=st.text_input("Public creator name or nickname",value=str(existing.get("display_name") or "")[:60],max_chars=60)
            st.caption("Public viewing can affect confidentiality or patent rights. Credit does not prevent copying; public copies may persist after removal. Share only what you are comfortable disclosing.")
            share_metrics=st.checkbox("Share selected information on the outer ring",value=existing.get("share_metrics") is True)
            previous=existing.get("metrics") if isinstance(existing.get("metrics"),dict) else {}
            metrics={}
            for field,label in [["cost","Cost estimate"],["crew","Crew / capacity"],["mass","Mass"],["power","Power / energy source"],["duration","Duration"],["shield","Shielding"]]:
                metrics[field]=st.text_input("Public "+label,value=str(previous.get(field) or "")[:24],max_chars=24,help="Optional, unverified concept estimate. Leave blank to keep private.")
            save=st.form_submit_button("Save showcase settings")
        if not save:return
        if enabled and (not title.strip() or (credit and not display.strip())):
            st.error("Enter a public title and, if credit is selected, a display name.");return
        if not row.get("updated_at"):st.warning("Refresh the project before saving.");return
        payload={"enabled":enabled,"title":title.strip(),"outline":outline,"credit":credit,"display_name":display.strip() if credit else "","share_metrics":share_metrics,"metrics":{k:v.strip() for k,v in metrics.items() if v.strip()}}
        try:
            params=urlencode({"id":"eq."+pid,"user_id":"eq."+owner,"updated_at":"eq."+row["updated_at"],"select":"id,user_id"})
            raw=json.dumps({"project_data":{**data,"community_showcase":payload},"updated_at":datetime.now(timezone.utc).isoformat()},allow_nan=False).encode()
            req=Request(project_url+"/rest/v1/user_projects?"+params,data=raw,method="PATCH",headers={"apikey":public_config(project_url),"Authorization":"Bearer "+token,"Content-Type":"application/json","Prefer":"return=representation"})
            with build_opener(NoRedirect()).open(req,timeout=25) as res: result=json.loads(res.read(100001))
            if not isinstance(result,list) or len(result)!=1 or result[0].get("id")!=pid or result[0].get("user_id")!=owner:raise ValueError("Not confirmed")
        except (OSError,ValueError,TypeError,KeyError):
            st.warning("Showcase setting not confirmed. Refresh saved projects and retry.");return
        for k in ("universal_cloud_rows","studio_only_cloud_rows"):st.session_state.pop(k,None)
        st.success("Public concept enabled." if enabled else "Concept removed from public rotation.")
