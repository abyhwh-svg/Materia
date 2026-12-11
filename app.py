"""Materia - Global Materials Laboratory."""

import streamlit as st
import pandas as pd
import plotly.express as px

import catalog
import engine
import fields
import oscillation
import quantum
import chamber
import resources
import usgs_atlas
import universal_account
st.set_page_config(
    page_title="Materia",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)
universal_account.initialize_account_state()

# MOTHERBOARD CENTRAL LOGIN

with st.sidebar:
    st.header("Materia workspace")

    if not st.user.is_logged_in:
        st.info("Connect to your existing Motherboard account.")

        if st.button("Sign in with Motherboard"):
            st.login()

    else:
        st.success("Signed in to Materia")
        st.caption("Independent workspace · Materia projects only")

        st.write(st.user.get("email", "Connected user"))

        if st.button("Sign out of Materia"):
            st.logout()

    st.link_button(
        "Open Motherboard",
        "https://intergalactic-motherboard.onrender.com/"
    )
# REQUIRE MOTHERBOARD AUTHENTICATION
if not st.user.is_logged_in:
    st.title("🌐 MATERIA")
    st.subheader("Motherboard Account Required")

    st.info(
        "Create or connect your free Motherboard account "
        "to access the scientific laboratories."
    )

    if st.button("Connect Motherboard Account"):
        st.login()

    st.link_button(
        "Create a Free Account",
        "https://intergalactic-motherboard.onrender.com/"
    )

    st.stop()
# UNIVERSAL PERSONAL PROJECT WORKSPACE
with st.sidebar:
    st.divider()
    universal_account.display_user_projects()
    st.divider()
# WEBSITE APPEARANCE

st.markdown("""
<style>
.stApp {
    background: #08111e;
    color: #e2edf7;
}
h1, h2, h3 {
    color: #8ed9ef !important;
}
[data-testid="stSidebar"] {
    background: #21132f;
    border-right: 1px solid #654581;
}
</style>
""", unsafe_allow_html=True)


st.title("🌐 MATERIA")

st.caption(
    "Global Materials, Environmental Forces "
    "& Quantum Physics Laboratory"
)


# MATERIAL DATABASE

columns = [
    "Material",
    "Symbol",
    "Family",
    "State",
    "Density kg/m³",
    "Melting point °C",
    "Atomic number"
]

materials = pd.DataFrame(
    catalog.rows,
    columns=columns
)


# NAVIGATION

page = st.sidebar.radio(
    "Scientific laboratories",
    [
        "Global Materials Atlas",
        "USGS Resource Intelligence",
        "Materials Library",
        "Fields and Forces",
        "Oscillation Laboratory",
        "Quantum Laboratory",
        "Environmental Chamber",
        "Combination Laboratory"
    ]
)


# GLOBAL MATERIALS ATLAS

if page == "USGS Resource Intelligence":
    usgs_atlas.show()

elif page == "Global Materials Atlas":

    st.header("Global Materials Atlas")

    category = st.radio(
        "Select Earth view",
        catalog.globe_categories,
        horizontal=True
    )

    selected = materials.copy()

    if category in [
        "Solids", "Liquids", "Gases"
    ]:

        state = {
            "Solids": "Solid",
            "Liquids": "Liquid",
            "Gases": "Gas"
        }[category]

        selected = selected[
            selected["State"] == state
        ]

    elif category == "Hard materials":

        selected = selected[
            selected["Family"].isin([
                "Metal",
                "Ceramic",
                "Semiconductor"
            ])
        ]

    elif category == "Soft materials":

        selected = selected[
            selected["Family"].isin([
                "Polymer",
                "Elastomer"
            ])
        ]

    elif category == "Quantum materials":

        selected = selected[
            selected["Family"] == "Quantum"
        ]

    elif category in ["Plasma", "Composites"]:

        selected = selected.iloc[0:0]

    options = ["All in category"] + (
        selected["Material"].tolist()
    )

    choice = st.selectbox(
        "Select material",
        options
    )

    if choice != "All in category":

        selected = selected[
            selected["Material"] == choice
        ]

    locations = pd.DataFrame(
        catalog.geo_rows,
        columns=["Material", "Country"]
    )

    locations = locations.merge(
        selected,
        on="Material"
    )

    measurement = st.selectbox(
        "Globe measurement",
        [
            "Reference locations",
            "Total resources",
            "Recoverable reserves",
            "Annual production"
        ]
    )

    metric_map = {
        "Total resources": "resource_quantity",
        "Recoverable reserves": "recoverable_reserves",
        "Annual production": "annual_production"
    }

    locations["Bubble diameter"] = 14.0
    locations["Measurement"] = "Reference location"

    if measurement != "Reference locations":

        if choice == "All in category":

            st.info(
                "Select one material to compare "
                "resource quantities consistently."
            )

        else:

            metric =metric_map[measurement]


            records = resources.globe_bubbles(
                choice,
                metric
            )

            if records:

                bubble_data = pd.DataFrame([
                    {
                        "Material": r["material"],
                        "Country": r["country"],
                        "Quantity": r[metric],
                        "Unit": r["quantity_unit"],
                        "Source": r["source"],
                        "Updated": r["last_updated"],
                        "Diameter": (
                            2 * r["bubble_radius"]
                        )
                    }
                    for r in records
                ])

                locations = locations.merge(
                    bubble_data,
                    on=["Material", "Country"],
                    how="inner"
                )

                locations["Bubble diameter"] = (
                    locations["Diameter"]
                )

                locations["Measurement"] = (
                    locations["Quantity"].astype(str)
                    + " "
                    + locations["Unit"]
                )

            else:

                st.warning(
                    "Verified quantities are not "
                    "available for this material. "
                    "Showing reference locations."
                )

    hover_columns = {
        "Density kg/m³": True,
        "Country": True,
        "Measurement": True,
        "Bubble diameter": False
    }

    for column in ["Source", "Updated"]:

        if column in locations.columns:
            hover_columns[column] =True

    fig = px.scatter_geo(
        locations,
        locations="Country",
        locationmode="ISO-3",
        color="Material",
        hover_name="Material",
        hover_data=hover_columns,
        size="Bubble diameter",
        projection="orthographic"
    )

    for trace in fig.data:
        trace.marker.sizemode ="diameter"
        trace.marker.sizeref = 1
        trace.marker.opacity = 0.65
        trace.marker.line.width = 1
        trace.marker.line.color ="#8ED9EF"

    fig.update_geos(
        showland=True,
        landcolor="#627b76",
        showocean=True,
        oceancolor="#123958",
        showcountries=True,
        countrycolor="#a4b9b8",
        showcoastlines=True,
        coastlinecolor="#91b3c6",
        bgcolor="#08111e"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#08111e",
        height=600,
        margin=dict(l=0, r=0, t=0, b=0)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Rotate the globe to explore reference "
        "producing regions. Markers currently "
        "have equal size because verified "
        "resource quantities are not loaded."
    )

    if locations.empty:

        st.info(
            "No geographic records are loaded "
            "for this selection yet."
        )

    st.dataframe(
        selected,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Resource Economics")

    st.info(
        "Verified reserves, production volumes, "
        "market prices, supplier availability "
        "and shipping estimates will be "
        "connected in a later stage."
    )


# MATERIALS LIBRARY

elif page == "Materials Library":

    st.header("Materials Library")

    search = st.text_input(
        "Search materials, symbols or families"
    )

    results = pd.DataFrame(
        catalog.search_materials(search),
        columns=columns
    )

    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Periodic Table Reference")

    import periodictable

    elements = []

    for element in periodictable.elements:

        if element.number > 0:

            elements.append({
                "Atomic number": element.number,
                "Symbol": element.symbol,
                "Element": element.name.title(),
                "Atomic mass": element.mass
            })

    st.dataframe(
        pd.DataFrame(elements),
        use_container_width=True,
        hide_index=True
    )


# FIELDS AND FORCES

elif page == "Fields and Forces":

    st.header("Invisible World Laboratory")

    mass = st.number_input(
        "Mass (kg)", min_value=0.0, value=10.0
    )

    environment = st.selectbox(
        "Gravitational environment",
        list(fields.ENVIRONMENTS.keys())
    )

    gravity = fields.ENVIRONMENTS[environment]

    temperature = st.number_input(
        "Temperature (K)",
        min_value=0.01,
        value=293.15
    )

    pressure = st.number_input(
        "Pressure (Pa)",
        min_value=0.0,
        value=101325.0
    )

    magnetic = st.number_input(
        "Magnetic field (T)",
        min_value=0.0,
        value=0.0
    )

    result = fields.environment_assessment(
        mass,
        gravity,
        temperature,
        pressure,
        magnetic
    )

    st.metric(
        "Gravitational force",
        f"{result['weight_n']:.3f} N"
    )

    st.json(result)


# OSCILLATION LABORATORY

elif page == "Oscillation Laboratory":

    st.header("Oscillation & Resonance")

    import numpy as np

    frequency = st.slider(
        "Frequency (Hz)", 0.1, 20.0, 2.0
    )

    amplitude = st.slider(
        "Amplitude (mm)", 1.0, 100.0, 20.0
    )

    decay = st.slider(
        "Decay rate (1/s)", 0.0, 2.0, 0.3
    )

    time = np.linspace(0, 5, 1000)

    displacement = (
        amplitude
        * np.exp(-decay * time)
        * np.cos(2 * np.pi * frequency * time)
    )

    wave = pd.DataFrame({
        "Time (s)": time,
        "Displacement (mm)": displacement
    })

    fig = px.line(
        wave,
        x="Time (s)",
        y="Displacement (mm)",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.metric(
        "Oscillation period",
        f"{oscillation.period(frequency):.4f} s"
    )


# QUANTUM LABORATORY

elif page == "Quantum Laboratory":

    st.header("Quantum Physics & Locking")

    material = st.selectbox(
        "Superconducting material",
        list(quantum.SUPERCONDUCTORS.keys())
    )

    temperature = st.slider(
        "Temperature (K)", 1.0, 300.0, 77.0
    )

    magnetic = st.slider(
        "Magnetic field (T)", 0.0, 10.0, 0.5
    )

    result = quantum.quantum_locking(
        material,
        temperature,
        magnetic
    )

    st.json(result)

    st.warning(
        "Temperature screening does not "
        "confirm quantum locking."
    )


# ENVIRONMENTAL CHAMBER

elif page == "Environmental Chamber":

    st.header("Combined Testing Chamber")

    material = st.selectbox(
        "Material",
        materials["Material"].tolist()
    )

    volume = st.number_input(
        "Volume (liters)",
        min_value=0.01,
        value=1.0
    )

    gravity = st.number_input(
        "Gravity (m/s²)",
        min_value=0.0,
        value=9.81
    )

    temperature = st.number_input(
        "Temperature (K)",
        min_value=0.01,
        value=293.15
    )

    pressure = st.number_input(
        "Pressure (Pa)",
        min_value=0.0,
        value=101325.0
    )

    magnetic = st.number_input(
        "Magnetic field (T)",
        min_value=0.0,
        value=0.0
    )

    if st.button("Assess material"):

        result = chamber.assess_material(
            material,
            volume,
            gravity,
            temperature,
            pressure,
            magnetic
        )

        st.json(result["material"])
        st.json(result["mass_and_weight"])
        st.json(result["environment"])
        st.json(result["thermal_screening"])

        if result["quantum"] is not None:
            st.json(result["quantum"])

        st.write(result["limitations"])


# COMBINATION LABORATORY

elif page == "Combination Laboratory":

    st.header("Material Combination Laboratory")

    left, middle, right = st.columns([4, 1, 4])

    with left:

        first = st.selectbox(
            "Material A",
            materials["Material"].tolist()
        )

    with middle:
        st.header("+")

    with right:

        second = st.selectbox(
            "Material B",
            materials["Material"].tolist(),
            index=1
        )

    if st.button("Compare materials"):

        result = chamber.compare_materials(
            [first, second]
        )

        st.dataframe(
            pd.DataFrame(result),
            use_container_width=True
        )

        st.info(
            "This currently compares physical "
            "properties. It does not predict "
            "chemical reactions or new compounds."
        )


st.sidebar.divider()

st.sidebar.caption(
    "Materia V1 — Independent scientific engine"
)
