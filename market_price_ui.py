import csv
from io import StringIO

import streamlit as st
from market_prices import latest_benchmarks, SOURCE_PAGE, LICENSE_URL

@st.cache_data(ttl=21600,show_spinner=False)
def benchmarks():
    try:
        return latest_benchmarks(),None
    except Exception:
        return {},"Published price data is temporarily unavailable or its format changed."

MATERIA_LOCALIZED_UI = True
MATERIA_MARKET_DISPLAY_BUILD = 2

_COLUMNS = ("Material", "USD/kg", "Observation month", "Original value", "Original unit", "Status")


def _benchmark_rows(records):
    """Canonical names, source values, units, and status for export."""
    return [{
        "Material": name,
        "USD/kg": record["unit_price_usd_per_kg"],
        "Observation month": record["price_as_of"][:7],
        "Original value": record["original_value"],
        "Original unit": record["original_unit"],
        "Status": "Older benchmark" if record["stale"] else "Latest published observation",
    } for name, record in records.items()]


def _display_rows(rows, t):
    """Only translate visible text; never mutate the source/export rows."""
    return [{**row, "Material": t(row["Material"]), "Status": t(row["Status"])} for row in rows]


def _original_csv(rows):
    stream = StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=_COLUMNS)
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def show(t=lambda value: value):
    st.header(t("Material market pricing"))
    st.caption(t("Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers."))
    if st.button(t("Refresh market source"),key="market_refresh"):
        benchmarks.clear()
    records,error=benchmarks()
    if error: st.warning(t(error))
    if records:
        rows = _benchmark_rows(records)
        st.dataframe(_display_rows(rows, t),hide_index=True,use_container_width=True,column_config={key:st.column_config.Column(t(key)) for key in _COLUMNS if t(key)!=key})
        st.download_button(t("Download original CSV"), data=_original_csv(rows), file_name="materia_market_benchmarks.csv", mime="text/csv", key="market_original_data")
    st.link_button(t("World Bank commodity price source"),SOURCE_PAGE)
    st.link_button(t("Dataset and attribution"),LICENSE_URL)
    st.caption(t("Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote."))
