import streamlit as st
import plotly.express as px
from data_importer import load_usgs

@st.cache_data
def dataset():
    return load_usgs()

MATERIA_LOCALIZED_UI = True


def show(t=lambda value: value):
    labels = {"Commodity":"Commodity", "Country":"Country", "Section":"Source section", "Statistics":"Statistic", "Statistics_detail":"Measurement detail", "Unit":"Unit", "Year":"Reporting year", "Value":"Value", "Notes":"Notes", "Numeric value":"Value"}
    table_labels = {key: st.column_config.Column(t(label)) for key, label in labels.items() if t(label) != key}
    st.header(t("USGS Global Resource Intelligence"))
    try:
        df = dataset()
    except (OSError, ValueError) as exc:
        st.error(str(exc))
        return
    st.caption(t("USGS MCS 2026 • Historical statistics, not live supplier inventory"))
    a,b,c = st.columns(3)
    a.metric(t("Source records"), len(df))
    b.metric(t("Commodity labels"), df.Commodity.nunique())
    c.metric(t("Source country / group labels"), df.Country.nunique())
    commodity = st.selectbox(t("Commodity"), sorted(df.Commodity.unique()), index=sorted(df.Commodity.unique()).index("Copper"), format_func=t, key="usgs_commodity")
    d = df[df.Commodity == commodity]
    section = st.selectbox(t("Source section"), sorted(d.Section.unique()), index=len(sorted(d.Section.unique()))-1, format_func=t, key="usgs_source_section")
    d = d[d.Section == section]
    stat = st.selectbox(t("Statistic"), sorted(d.Statistics.unique()), format_func=t, key="usgs_statistic")
    d = d[d.Statistics == stat]
    detail = st.selectbox(t("Measurement detail"), sorted(d.Statistics_detail.dropna().unique()), format_func=t, key="usgs_measurement_detail")
    d = d[d.Statistics_detail == detail]
    unit = st.selectbox(t("Unit"), sorted(d.Unit.fillna("Not specified").unique()), format_func=t, key="usgs_unit")
    d = d[d.Unit.fillna("Not specified") == unit]
    year = st.selectbox(t("Reporting year"), sorted(d.Year.unique(), reverse=True))
    d = d[d.Year == year]
    aliases = {"Burma":"Myanmar", "Korea, Republic of":"South Korea", "Korea, North":"North Korea", "Congo (Kinshasa)":"Democratic Republic of the Congo", "Côte d’Ivoire":"Ivory Coast", "The Bahamas":"Bahamas"}
    m = d[~d.Country.isin(["World total", "Other countries", "China, Germany, and Russia"])].copy()
    m = m[m["Numeric value"].notna() & (m["Numeric value"] > 0)]
    m["Map country"] = m.Country.replace(aliases)
    if m.Country.duplicated().any():
        st.warning(t("Multiple records per country: globe withheld to avoid double counting."))
    elif not m.empty:
        fig = px.scatter_geo(m, locations="Map country", locationmode="country names", size="Numeric value", hover_name="Country", hover_data=["Value","Unit","Year","Notes"], projection="orthographic", size_max=55, labels={key: t(label) for key,label in labels.items()})
        fig.update_geos(showland=True, landcolor="#627b76", showocean=True, oceancolor="#123958", showcountries=True, bgcolor="#08111e")
        fig.update_layout(template="plotly_dark", height=580, margin=dict(l=0,r=0,t=0,b=0))
        st.plotly_chart(fig, use_container_width=True)
    st.caption(t("Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map."))
    st.dataframe(d.drop(columns="Numeric value"), hide_index=True, use_container_width=True, column_config={key: value for key,value in table_labels.items() if key in d.columns and key != "Numeric value"})
    st.download_button(t("Download selected records"), d.to_csv(index=False), "materia_selection.csv", "text/csv")
    with st.expander(t("Search all source records")):
        q = st.text_input(t("Search commodity, country or statistic"))
        results = df[df[["Commodity","Country","Statistics"]].apply(lambda col: col.str.contains(q,case=False,regex=False,na=False)).any(axis=1)]
        st.dataframe(results, hide_index=True, use_container_width=True, column_config={key: value for key,value in table_labels.items() if key in results.columns})
