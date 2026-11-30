"""Materia - Global Resource Intelligence.

Independent geographic and economic engine.
Unknown quantities and prices remain unreported.
"""

import math
import catalog


# EARTH CONSTANT

EARTH_RADIUS_KM = 6371.0088


# RESOURCE DATABASE

RESOURCE_RECORDS = [
    {
        "material": material,
        "country": country,
        "region": None,
        "latitude": None,
        "longitude": None,
        "resource_quantity": None,
        "recoverable_reserves": None,
        "annual_production": None,
        "quantity_unit": None,
        "commercial_availability": None,
        "purity_grade": None,
        "price_per_kg": None,
        "currency": None,
        "shipping_cost": None,
        "source": "Starter catalog - unverified",
        "last_updated": None,
        "verified": False
    }
    for material, country in catalog.geo_rows
]

# COPPER DATA - USGS 2026

COPPER_DATA = {
    "CHL": (5300000, 180000000),
    "PER": (2700000, 85000000)
}

for record in RESOURCE_RECORDS:
    if record["material"] == "Copper":
        code = record["country"]
        if code in COPPER_DATA:
            production, reserves = COPPER_DATA[code]
            record["annual_production"] = production
            record["recoverable_reserves"] = reserves
            record["quantity_unit"] = "metric tonnes"
            record["source"] = "USGS MCS 2026 (2025 estimate)"
            record["last_updated"] = "2026"
            record["verified"] = True


# 1. SEARCH GLOBAL RESOURCES

def search_resources(material=None, country=None):

    results = RESOURCE_RECORDS.copy()

    if material:
        results = [
            r for r in results
            if r["material"].lower() == material.lower()
        ]

    if country:
        results = [
            r for r in results
            if r["country"].upper() == country.upper()
        ]

    return [r.copy() for r in results]


# 2. GEOGRAPHIC DISTANCE

def distance_km(lat1, lon1, lat2, lon2):

    for lat in [lat1, lat2]:
        if not -90 <= lat <= 90:
            raise ValueError("Invalid latitude")

    for lon in [lon1, lon2]:
        if not -180 <= lon <= 180:
            raise ValueError("Invalid longitude")

    p1 = math.radians(lat1)
    p2 = math.radians(lat2)

    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)

    a = (
        math.sin(dp / 2) ** 2
        + math.cos(p1)
        * math.cos(p2)
        * math.sin(dl / 2) ** 2
    )

    a = min(1.0, max(0.0, a))

    return (
        2 * EARTH_RADIUS_KM
        * math.asin(math.sqrt(a))
    )


# 3. PROPORTIONAL BUBBLE RADIUS

def bubble_radius(
        quantity,
        maximum_quantity,
        maximum_radius=50):

    values = [
        quantity,
        maximum_quantity,
        maximum_radius
    ]

    if not all(math.isfinite(v) for v in values):
        raise ValueError("Invalid bubble input")

    if quantity < 0 or maximum_quantity <= 0:
        raise ValueError("Invalid resource quantity")

    if quantity > maximum_quantity:
        raise ValueError("Quantity exceeds scale")

    if maximum_radius <= 0:
        raise ValueError("Invalid radius")

    return maximum_radius * math.sqrt(
        quantity / maximum_quantity
    )


# 4. MATERIAL PROCUREMENT COST

def procurement_cost(
        quantity_kg,
        price_per_kg,
        shipping_cost=0,
        handling_cost=0,
        import_cost=0,
        tax_rate=0):

    values = [
        quantity_kg,
        price_per_kg,
        shipping_cost,
        handling_cost,
        import_cost,
        tax_rate
    ]

    if any(
        not math.isfinite(v) or v < 0
        for v in values
    ):
        raise ValueError("Invalid economic input")

    material_cost = quantity_kg * price_per_kg

    subtotal = (
        material_cost
        + shipping_cost
        + handling_cost
        + import_cost
    )

    tax = subtotal * tax_rate
    total = subtotal + tax

    return {
        "quantity_kg": quantity_kg,
        "material_cost": material_cost,
        "shipping_cost": shipping_cost,
        "handling_cost": handling_cost,
        "import_cost": import_cost,
        "estimated_tax": tax,
        "total_cost": total,
        "effective_cost_per_kg": (
            total / quantity_kg
            if quantity_kg > 0 else None
        ),
        "limitation": (
            "Estimated costs using supplied values "
            "in a single currency."
        )
    }


# 5. RESOURCE RANKING

def rank_resources(
        material,
        metric="annual_production"):

    allowed = [
        "resource_quantity",
        "recoverable_reserves",
        "annual_production"
    ]

    if metric not in allowed:
        raise ValueError("Invalid ranking metric")

    records = [
        r for r in search_resources(material)
        if r["verified"]
        and r[metric] is not None
        and r["quantity_unit"] is not None
        and r["last_updated"] is not None
    ]

    units = {
        r["quantity_unit"] for r in records
    }

    dates = {
        r["last_updated"] for r in records
    }

    if len(units) > 1 or len(dates) > 1:
        raise ValueError(
            "Comparable units and dates required"
        )

    return sorted(
        records,
        key=lambda r: r[metric],
        reverse=True
    )


# 6. PREPARE PROPORTIONAL GLOBE BUBBLES

def globe_bubbles(
        material,
        metric="annual_production"):

    records = rank_resources(material, metric)

    if not records:
        return []

    maximum = max(r[metric] for r in records)

    if maximum <= 0:
        return []

    return [
        {
            **record,
            "bubble_radius": bubble_radius(
                record[metric],
                maximum
            )
        }
        for record in records
    ]


# 7. RESOURCE AVAILABILITY SUMMARY

def resource_summary(material):

    records = search_resources(material)

    return {
        "material": material,
        "reference_locations": [
            r["country"] for r in records
        ],
        "reference_records": len(records),
        "verified_records": sum(
            r["verified"] for r in records
        ),
        "price_records": sum(
            r["price_per_kg"] is not None
            for r in records
        ),
        "quantity_records": sum(
            r["annual_production"] is not None
            for r in records
        )
    }