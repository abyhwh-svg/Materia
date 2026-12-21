import json
from pathlib import Path

import streamlit as st
import plotly.express as px
from data_importer import load_usgs

@st.cache_data
def dataset():
    return load_usgs()

MATERIA_LOCALIZED_UI = True
MATERIA_USGS_DISPLAY_BUILD = 2

_TRANSLATABLE_COLUMNS = (
    "MCS chapter", "Section", "Commodity", "Country", "Statistics",
    "Statistics_detail", "Unit", "Is critical mineral 2025",
)
_SEARCH_COLUMNS = ["Commodity", "Country", "Statistics"]


def _locale_labels():
    # Static locale data: no translation API requests, no modification to datasets.
    return json.loads(Path(__file__).with_name("usgs_display_locales.json").read_text(encoding="utf-8"))


def _make_display_label(df, t, locale, translations):
    """Translate presentation labels, never the source identifiers."""
    terms = translations.get("labels", {}).get(locale, {})
    countries = translations.get("country", {}).get(locale, {})
    options = translations.get("options", {}).get(locale, {})
    commodity_names = {s.casefold(): s for s in df.Commodity.dropna().unique() if isinstance(s, str)}

    def label(column, value):
        if not isinstance(value, str):
            return value
        if column == "Country":
            return terms.get(value, countries.get(value, t(value)))
        if column == "MCS chapter":
            match = commodity_names.get(value.casefold())
            if match is not None:
                translated = t(match)
                if translated != match:
                    return translated
            return value
        if column == "Is critical mineral 2025":
            return terms.get(value, value)
        if column == "header":
            return terms.get(value, t(value))
        return options.get(column, {}).get(value, terms.get(value, t(value)))

    return label


def _display_rows(df, label):
    display = df.copy()
    for column in _TRANSLATABLE_COLUMNS:
        if column in display.columns:
            display[column] = display[column].map(lambda value: label(column, value))
    return display


def _search_records(df, q, label):
    """Match canonical and displayed text, then return canonical records."""
    raw = df[_SEARCH_COLUMNS]
    localized = _display_rows(raw, label)
    raw_match = raw.apply(lambda col: col.str.contains(q, case=False, regex=False, na=False))
    local_match = localized.apply(lambda col: col.str.contains(q, case=False, regex=False, na=False))
    return df[(raw_match | local_match).any(axis=1)]


def show(t=lambda value: value, locale="en"):
    st.header(t("USGS Global Resource Intelligence"))
    try:
        df = dataset()
    except (OSError, ValueError) as exc:
        st.error(str(exc))
        return
    try:
        translations = _locale_labels()
    except (OSError, ValueError):
        translations = {}  # Existing interface terms still work if locale file is unavailable.
    label = _make_display_label(df, t, locale, translations)
    labels = {"MCS chapter":"MCS chapter", "Commodity":"Commodity", "Country":"Country", "Section":"Source section", "Statistics":"Statistic", "Statistics_detail":"Measurement detail", "Unit":"Unit", "Year":"Reporting year", "Value":"Value", "Notes":"Notes", "Numeric value":"Value", "Is critical mineral 2025":"Is critical mineral 2025", "Other notes":"Other notes"}
    table_labels = {key: st.column_config.Column(label("header", title)) for key, title in labels.items() if label("header", title) != key}
    st.caption(t("USGS MCS 2026 • Historical statistics, not live supplier inventory"))
    a,b,c = st.columns(3)
    a.metric(t("Source records"), len(df))
    b.metric(t("Commodity labels"), df.Commodity.nunique())
    c.metric(t("Source country / group labels"), df.Country.nunique())
    commodity = st.selectbox(t("Commodity"), sorted(df.Commodity.unique()), index=sorted(df.Commodity.unique()).index("Copper"), format_func=lambda value: label("Commodity", value), key="usgs_commodity")
    d = df[df.Commodity == commodity]
    section = st.selectbox(t("Source section"), sorted(d.Section.unique()), index=len(sorted(d.Section.unique()))-1, format_func=lambda value: label("Section", value), key="usgs_source_section")
    d = d[d.Section == section]
    stat = st.selectbox(t("Statistic"), sorted(d.Statistics.unique()), format_func=lambda value: label("Statistics", value), key="usgs_statistic")
    d = d[d.Statistics == stat]
    detail = st.selectbox(t("Measurement detail"), sorted(d.Statistics_detail.dropna().unique()), format_func=lambda value: label("Statistics_detail", value), key="usgs_measurement_detail")
    d = d[d.Statistics_detail == detail]
    unit = st.selectbox(t("Unit"), sorted(d.Unit.fillna("Not specified").unique()), format_func=lambda value: label("Unit", value), key="usgs_unit")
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
        # Canonical map location and numeric bubble size are retained in the display copy.
        fig = px.scatter_geo(_display_rows(m, label), locations="Map country", locationmode="country names", size="Numeric value", hover_name="Country", hover_data={"Map country": False, "Numeric value": False, "Value": True, "Unit": True, "Year": True, "Notes": True}, projection="orthographic", size_max=55, labels={key: label("header", title) for key,title in labels.items()})
        fig.update_geos(showland=True, landcolor="#627b76", showocean=True, oceancolor="#123958", showcountries=True, bgcolor="#08111e")
        fig.update_layout(template="plotly_dark", height=580, margin=dict(l=0,r=0,t=0,b=0))
        st.plotly_chart(fig, use_container_width=True)
    st.caption(t("Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map."))
    st.dataframe(_display_rows(d.drop(columns="Numeric value"), label), hide_index=True, use_container_width=True, column_config={key: value for key,value in table_labels.items() if key in d.columns and key != "Numeric value"})
    st.download_button(t("Download selected records"), d.to_csv(index=False), "materia_selection.csv", "text/csv")
    with st.expander(t("Search all source records")):
        q = st.text_input(t("Search commodity, country or statistic"))
        results = _search_records(df, q, label)
        st.dataframe(_display_rows(results, label), hide_index=True, use_container_width=True, column_config={key: value for key,value in table_labels.items() if key in results.columns})
