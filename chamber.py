"""Materia - Combined Environmental Testing Chamber.

Independent scientific assessment service.
Educational models, not certified engineering predictions.
"""

import engine
import catalog
import fields
import oscillation
import quantum


def get_material(name):

    for row in catalog.rows:
        if row[0].lower() == name.lower():
            return {
                "name": row[0],
                "symbol": row[1],
                "family": row[2],
                "reference_state": row[3],
                "density_kg_m3": row[4],
                "melting_point_c": row[5],
                "atomic_number": row[6]
            }

    raise ValueError("Material not found")


def assess_material(
        material_name,
        volume_l=1.0,
        gravity_m_s2=9.81,
        temperature_k=293.15,
        pressure_pa=101325,
        magnetic_field_t=0.0,
        frequency_hz=2.0,
        amplitude_mm=10.0,
        decay_s_inv=0.1):

    material = get_material(material_name)

    engine.check(temperature_k, strict=True)

    mass_result = engine.mass_weight(
        material["density_kg_m3"],
        volume_l,
        gravity_m_s2
    )

    environment = fields.environment_assessment(
        mass_result["mass_kg"],
        gravity_m_s2,
        temperature_k,
        pressure_pa,
        magnetic_field_t
    )

    vibration = oscillation.simulate(
        frequency_hz,
        amplitude_mm,
        decay_s_inv
    )

    temperature_c = temperature_k - 273.15

    melting_point = material["melting_point_c"]

    thermal_screening = {
        "temperature_c": temperature_c,
        "reference_melting_point_c": melting_point,
        "above_reference_melting_point": (
            None if melting_point is None
            else temperature_c >= melting_point
        ),
        "limitation": (
            "Reference melting point only; "
            "pressure-dependent phase changes "
            "are not modeled."
        )
    }

    quantum_result = None

    quantum_names = {
        "YBCO": "YBCO",
        "Niobium": "Niobium",
        "Magnesium diboride": "MgB2"
    }

    if material["name"] in quantum_names:

        quantum_result = quantum.quantum_locking(
            quantum_names[material["name"]],
            temperature_k,
            magnetic_field_t
        )

    return {
        "schema_version": "1.0",
        "material": material,
        "mass_and_weight": mass_result,
        "environment": environment,
        "thermal_screening": thermal_screening,
        "oscillation": vibration,
        "quantum": quantum_result,
        "reference_countries":
            catalog.material_locations(
                material["name"]
            ),
        "limitations": [
            "Independent models, not coupled physics",
            "Reference density held constant",
            "No chemical reaction prediction",
            "No structural failure prediction",
            "No confirmed quantum locking",
            "Educational assessment only"
        ]
    }


def compare_materials(
        material_names,
        volume_l=1.0,
        gravity_m_s2=9.81):

    results = []

    for name in material_names:

        material = get_material(name)

        result = engine.mass_weight(
            material["density_kg_m3"],
            volume_l,
            gravity_m_s2
        )

        results.append({
            "material": material["name"],
            "density_kg_m3":
                material["density_kg_m3"],
            "mass_kg": result["mass_kg"],
            "weight_n": result["weight_n"]
        })

    return results