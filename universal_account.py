
import streamlit as st

MOTHERBOARD_URL = (
    "https://intergalactic-motherboard.onrender.com"
)

ACCOUNT_BRIDGE_URL = (
    MOTHERBOARD_URL + "/account-bridge.js"
)

PLATFORM_NAME = "Materia"

def initialize_account_state():
    defaults = {
        "universal_user": None,
        "universal_projects": [],
        "universal_authenticated": False,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
