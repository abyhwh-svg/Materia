import streamlit as st
import requests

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


def independent_project_query():
    # Until a verified Motherboard handoff exists, every OIDC login is a
    # direct site session. URL parameters never grant universal access.
    return {"select": "platform,project_name,description,status",
            "platform": "eq.Materia", "order": "created_at.desc", "limit": "100"}


def get_user_projects():
    if not st.user.is_logged_in:
        return None

    source = "Account authentication"

    try:
        access_token = st.user.tokens["access"]

        source = "Motherboard configuration"

        config_response = requests.get(
            MOTHERBOARD_URL + "/api/config",
            timeout=60,
        )

        config_response.raise_for_status()
        config = config_response.json()

        database_url = config["supabase_url"].rstrip("/")
        publishable_key = config["supabase_publishable_key"]

        source = "Supabase project database"

        response = requests.get(
            database_url + "/rest/v1/user_projects",
            headers={
                "apikey": publishable_key,
                "Authorization": f"Bearer {access_token}",
                "Accept": "application/json",
            },
            params=independent_project_query(),
            timeout=30,
        )

        response.raise_for_status()
        rows = response.json()
        if not isinstance(rows, list):
            return None
        return [p for p in rows if isinstance(p, dict) and p.get("platform") == PLATFORM_NAME]

    except (KeyError, AttributeError):
        st.warning(
            "Account configuration or access token missing."
        )

    except requests.exceptions.HTTPError as error:
        response = error.response

        st.warning(
            f"{source}: HTTP {response.status_code}"
        )

        try:
            details = response.json()
            st.text(
                "Error code: "
                + str(details.get("code", "Unknown"))
            )
        except (ValueError, AttributeError):
            st.caption("No additional error code.")

    except requests.exceptions.RequestException:
        st.warning(
            "Motherboard database connection unavailable."
        )

    return None


def display_user_projects():
    st.subheader("My Materia Projects")

    projects = get_user_projects()

    if projects is None:
        st.caption("Projects could not be loaded.")
        return

    if not projects:
        st.caption("No projects available.")
        return

    for project in projects:
        with st.expander(project["project_name"]):
            st.write("Website:", project["platform"])
            st.write(
                project.get("description")
                or "No description"
            )
            st.write(
                "Status:",
                project.get("status")
                or "In Progress"
            )
