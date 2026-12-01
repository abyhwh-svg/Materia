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


def get_user_projects():
    if not st.user.is_logged_in:
        return []

    try:
        access_token = st.user.tokens["access"]

        config_response = requests.get(
            MOTHERBOARD_URL + "/api/config",
            timeout=60,
        )
        config_response.raise_for_status()
        config = config_response.json()

        database_url = config["supabase_url"].rstrip("/")
        publishable_key = config["supabase_publishable_key"]

        response = requests.get(
            database_url + "/rest/v1/user_projects",
            headers={
                "apikey": publishable_key,
                "Authorization": f"Bearer {access_token}",
                "Accept": "application/json",
            },
            params={
                "select": "*",
                "order": "created_at.desc",
            },
            timeout=30,
        )

        response.raise_for_status()
        return response.json()

    except KeyError:
        st.warning(
            "Account configuration or access token missing. "
            "Try signing out and signing in again."
        )

        except requests.exceptions.HTTPError as error:
        response = error.response

        if "/rest/v1/user_projects" in response.url:
            source = "Supabase project database"
        else:
            source = "Motherboard configuration"

        st.warning(
            f"{source}: HTTP {response.status_code}"
        )

        try:
            details = response.json()
            st.text(
                "Error code: "
                + str(details.get("code", "Unknown"))
            )
            st.text(
                "Reason: "
                + str(details.get("message", "Unknown"))
            )
        except (ValueError, AttributeError):
            st.caption("No additional error details.")

    except requests.exceptions.RequestException:
        st.warning(
            "Motherboard database connection unavailable."
        )

    return []


def display_user_projects():
    st.subheader("My Projects")

    projects = get_user_projects()

    if not projects:
        st.caption("No projects available.")
        return

    platforms = sorted({
        project["platform"]
        for project in projects
    })

    selected = st.selectbox(
        "Filter by website",
        ["All websites"] + platforms,
    )

    for project in projects:
        if (
            selected != "All websites"
            and project["platform"] != selected
        ):
            continue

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
