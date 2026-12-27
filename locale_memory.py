"""Tab-local UI locale continuity, independent of account and launch authorization."""


def sync_locale(st, bridge, languages):
    incoming = st.query_params.get("lang")
    selected = incoming if isinstance(incoming, str) and incoming in languages else None
    if incoming is not None and selected is None:
        selected = "en"
        st.query_params["lang"] = selected
    try:
        result = bridge(action="remember" if selected is not None else "restore",
                        locale=selected, allowed=list(languages),
                        key="network_locale_memory", default=None)
    except Exception:
        # Preference storage is optional; it must never block the public view or login.
        return
    # An explicit supported query parameter always beats an older browser preference.
    # The component result may be absent while its iframe starts; never block a view.
    if incoming is None and isinstance(result, dict) and result.get("ok") is True:
        saved = result.get("locale")
        if isinstance(saved, str) and saved in languages:
            st.query_params["lang"] = saved
            st.session_state["ns_network_language"] = saved
