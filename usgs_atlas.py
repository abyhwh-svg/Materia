import streamlit as st
import plotly.express as px
from data_importer import load_usgs

@st.cache_data
def dataset():
    return load_usgs()

def show():
    st.header("USGS Global Resource Intelligence")
    try:
        df = dataset()
    except (OSError, ValueError) as exc:
        st.error(str(exc))
        return
    st.caption("USGS MCS 2026 • Historical statistics, not live supplier inventory")
    a,b,c = st.columns(3)
    a.metric("Source records", len(df))
    b.metric("Commodity labels", df.Commodity.nunique())
    c.metric("Source country / group labels", df.Country.nunique())
    commodity = st.selectbox("Commodity", sorted(df.Commodity.unique()), index=sorted(df.Commodity.unique()).index("Copper"))
    d = df[df.Commodity == commodity]
    section = st.selectbox("Source section", sorted(d.Section.unique()), index=len(sorted(d.Section.unique()))-1)
    d = d[d.Section == section]
    stat = st.selectbox("Statistic", sorted(d.Statistics.unique()))
    d = d[d.Statistics == stat]
    detail = st.selectbox("Measurement detail", sorted(d.Statistics_detail.dropna().unique()))
    d = d[d.Statistics_detail == detail]
    unit = st.selectbox("Unit", sorted(d.Unit.fillna("Not specified").unique()))
    d = d[d.Unit.fillna("Not specified") == unit]
    year = st.selectbox("Reporting year", sorted(d.Year.unique(), reverse=True))
    d = d[d.Year == year]
    aliases = {"Burma":"Myanmar", "Korea, Republic of":"South Korea", "Korea, North":"North Korea", "Congo (Kinshasa)":"Democratic Republic of the Congo", "Côte d’Ivoire":"Ivory Coast", "The Bahamas":"Bahamas"}
    m = d[~d.Country.isin(["World total", "Other countries", "China, Germany, and Russia"])].copy()
    m = m[m["Numeric value"].notna() & (m["Numeric value"] > 0)]
    m["Map country"] = m.Country.replace(aliases)
    if m.Country.duplicated().any():
        st.warning("Multiple records per country: globe withheld to avoid double counting.")
    elif not m.empty:
        fig = px.scatter_geo(m, locations="Map country", locationmode="country names", size="Numeric value", hover_name="Country", hover_data=["Value","Unit","Year","Notes"], projection="orthographic", size_max=55)
        fig.update_geos(showland=True, landcolor="#627b76", showocean=True, oceancolor="#123958", showcountries=True, bgcolor="#08111e")
        fig.update_layout(template="plotly_dark", height=580, margin=dict(l=0,r=0,t=0,b=0))
        st.plotly_chart(fig, use_container_width=True)
    st.caption("Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.")
    st.dataframe(d.drop(columns="Numeric value"), hide_index=True, use_container_width=True)
    st.download_button("Download selected records", d.to_csv(index=False), "materia_selection.csv", "text/csv")
    with st.expander("Search all source records"):
        q = st.text_input("Search commodity, country or statistic")
        results = df[df[["Commodity","Country","Statistics"]].apply(lambda col: col.str.contains(q,case=False,regex=False,na=False)).any(axis=1)]
        st.dataframe(results, hide_index=True, use_container_width=True)
