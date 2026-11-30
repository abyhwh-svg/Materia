"""Materia - Fields and Forces Laboratory.

Independent educational physics models.
All calculations use SI units.
"""

import math
import engine

# PHYSICAL CONSTANTS

G = 6.67430e-11
R = 8.314462618
K_B = 1.380649e-23

# REFERENCE ENVIRONMENTS

ENVIRONMENTS = {
    "Earth": 9.80665,
    "Moon": 1.62,
    "Mars": 3.71,
    "Venus": 8.87,
    "Mercury": 3.70,
    "Jupiter cloud tops": 24.79,
    "Ideal weightlessness": 0.0
}


# 1. GRAVITATIONAL FIELD

def gravity_field(mass_kg, radius_m):
    mass = engine.check(mass_kg)
    radius = engine.check(radius_m, strict=True)

    return G * mass / radius ** 2


# 2. GRAVITATIONAL FORCE

def gravitational_force(mass_kg, gravity_m_s2):
    return engine.weight(mass_kg, gravity_m_s2)


# 3. PRESSURE FORCE

def pressure_force(pressure_pa, area_m2):
    return (
        engine.check(pressure_pa)
        * engine.check(area_m2)
    )


# 4. IDEAL GAS DENSITY

def gas_density(pressure_pa, temperature_k,
                molar_mass_kg_mol):

    p = engine.check(pressure_pa)
    t = engine.check(temperature_k, strict=True)
    m = engine.check(molar_mass_kg_mol, strict=True)

    return p * m / (R * t)


# 5. GAS PARTICLE SPACING

def particle_spacing(pressure_pa, temperature_k):

    n = engine.particle_density(
        pressure_pa, temperature_k
    )

    if n == 0:
        return None

    return n ** (-1 / 3)


# 6. PARTICLE THERMAL ENERGY

def thermal_energy(temperature_k):
    return 1.5 * K_B * engine.check(temperature_k)


# 7. THERMAL EXPANSION

def thermal_expansion(length_m, coefficient,
                      temperature_change_k):

    length = engine.check(length_m)

    if not all(math.isfinite(x) for x in
               [coefficient, temperature_change_k]):
        raise ValueError("Invalid thermal input")

    return length * coefficient * temperature_change_k


# 8. MAGNETIC FIELD ENERGY

def magnetic_field_energy(field_t, volume_m3):

    return (
        engine.magnetic_energy(field_t)
        * engine.check(volume_m3)
    )


# 9. ENVIRONMENTAL ASSESSMENT

def environment_assessment(
        mass_kg,
        gravity_m_s2,
        temperature_k,
        pressure_pa,
        magnetic_field_t):

    return {
        "mass_kg": engine.check(mass_kg),

        "weight_n": gravitational_force(
            mass_kg, gravity_m_s2
        ),

        "temperature_k": engine.check(
            temperature_k, strict=True
        ),

        "pressure_pa": engine.check(pressure_pa),

        "particle_density_m3": engine.particle_density(
            pressure_pa, temperature_k
        ),

        "particle_spacing_m": particle_spacing(
            pressure_pa, temperature_k
        ),

        "thermal_energy_per_particle_j":
            thermal_energy(temperature_k),

        "magnetic_energy_density_j_m3":
            engine.magnetic_energy(magnetic_field_t),

        "model": "Independent environmental calculations"
    }