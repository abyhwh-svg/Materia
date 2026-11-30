"""Materia - Global Materials Inventory.

Initial educational reference data.
Not live commercial or certified engineering data.
"""

# MATERIAL PROPERTIES
# Name, symbol, family, state, density kg/m3,
# melting point Celsius, atomic number

rows = [
    ("Aluminum", "Al", "Metal", "Solid", 2700, 660, 13),
    ("Titanium", "Ti", "Metal", "Solid", 4510, 1668, 22),
    ("Iron", "Fe", "Metal", "Solid", 7870, 1538, 26),
    ("Copper", "Cu", "Metal", "Solid", 8960, 1085, 29),
    ("Tungsten", "W", "Metal", "Solid", 19250, 3422, 74),
    ("Gold", "Au", "Metal", "Solid", 19320, 1064, 79),
    ("Silver", "Ag", "Metal", "Solid", 10490, 962, 47),
    ("Lithium", "Li", "Metal", "Solid", 534, 180.5, 3),
    ("Nickel", "Ni", "Metal", "Solid", 8908, 1455, 28),
    ("Silicon", "Si", "Semiconductor", "Solid", 2330, 1414, 14),
    ("Water", "H2O", "Liquid", "Liquid", 998, 0, None),
    ("Ethanol", "C2H6O", "Liquid", "Liquid", 789, -114, None),
    ("Argon", "Ar", "Gas", "Gas", 1.66, -189.3, 18),
    ("Helium", "He", "Gas", "Gas", 0.166, None, 2),
    ("Nitrogen", "N2", "Gas", "Gas", 1.165, -210, None),
    ("Oxygen", "O2", "Gas", "Gas", 1.331, -218.8, None),
    ("Neon", "Ne", "Gas", "Gas", 0.84, -248.6, 10),
    ("Xenon", "Xe", "Gas", "Gas", 5.46, -111.8, 54),
    ("Polyethylene (HDPE)", "PE", "Polymer", "Solid", 950, None, None),
    ("Silica glass", "SiO2", "Ceramic", "Solid", 2200, None, None),
    ("Natural rubber", "NR", "Elastomer", "Solid", 920, None, None),
    ("Graphite", "C", "Carbon", "Solid", 2260, None, 6),
    ("YBCO", "YBa2Cu3O7-x", "Quantum", "Solid", 6300, None, None),
    ("Niobium", "Nb", "Quantum", "Solid", 8570, 2477, 41),
    ("Magnesium diboride", "MgB2", "Quantum", "Solid", 2630, None, None),
]


# GEOGRAPHIC REFERENCE LOCATIONS
# Illustrative producing regions.
# Not a ranking of reserves or supplier availability.

geo_rows = [
    ("Aluminum", "AUS"),
    ("Aluminum", "GIN"),
    ("Iron", "AUS"),
    ("Iron", "BRA"),
    ("Copper", "CHL"),
    ("Copper", "PER"),
    ("Titanium", "CHN"),
    ("Titanium", "AUS"),
    ("Tungsten", "CHN"),
    ("Silicon", "CHN"),
    ("Helium", "USA"),
    ("Helium", "QAT"),
    ("Lithium", "AUS"),
    ("Lithium", "CHL"),
    ("Nickel", "IDN"),
    ("Gold", "AUS"),
    ("Gold", "CHN"),
    ("Silver", "MEX"),
    ("Natural rubber", "THA"),
    ("Natural rubber", "IDN"),
    ("Graphite", "CHN"),
    ("Niobium", "BRA"),
]


# GLOBAL RESOURCE RECORD STRUCTURE
# Future verified data for proportional globe bubbles.

resource_fields = [
    "material",
    "country",
    "region",
    "latitude",
    "longitude",
    "resource_quantity",
    "recoverable_reserves",
    "annual_production",
    "quantity_unit",
    "commercial_availability",
    "purity_grade",
    "price_per_kg",
    "currency",
    "shipping_cost",
    "source",
    "last_updated",
]


# GLOBE CATEGORIES

globe_categories = [
    "All materials",
    "Hard materials",
    "Soft materials",
    "Solids",
    "Liquids",
    "Gases",
    "Plasma",
    "Composites",
    "Quantum materials",
]


# INDEPENDENT DATABASE SEARCH

def search_materials(query):
    query = query.lower().strip()

    return [
        row for row in rows
        if query in " ".join(
            str(value) for value in row
        ).lower()
    ]


def materials_by_state(state):
    return [
        row for row in rows
        if row[3].lower() == state.lower()
    ]


def material_locations(material):
    return [
        country for name, country in geo_rows
        if name.lower() == material.lower()
    ]