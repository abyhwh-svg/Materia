import streamlit as st
from market_prices import latest_benchmarks, SOURCE_PAGE, LICENSE_URL

@st.cache_data(ttl=21600,show_spinner=False)
def benchmarks():
    try:
        return latest_benchmarks(),None
    except Exception:
        return {},"Published price data is temporarily unavailable or its format changed."

MATERIA_LOCALIZED_UI = True


def show(t=lambda value: value):
    st.header(t("Material market pricing"))
    st.caption(t("Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers."))
    if st.button(t("Refresh market source"),key="market_refresh"):
        benchmarks.clear()
    records,error=benchmarks()
    if error: st.warning(t(error))
    if records:
        st.dataframe([{"Material":n,"USD/kg":r["unit_price_usd_per_kg"],"Observation month":r["price_as_of"][:7],"Original value":r["original_value"],"Original unit":r["original_unit"],"Status":t("Older benchmark") if r["stale"] else t("Latest published observation")} for n,r in records.items()],hide_index=True,use_container_width=True,column_config={key:st.column_config.Column(t(key)) for key in ('Material','USD/kg','Observation month','Original value','Original unit','Status') if t(key)!=key})
    st.link_button(t("World Bank commodity price source"),SOURCE_PAGE)
    st.link_button(t("Dataset and attribution"),LICENSE_URL)
    st.caption(t("Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote."))
