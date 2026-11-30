"""Materia - Independent Quantum Physics Laboratory.

Educational quantum physics models.
SI units unless otherwise specified.
"""

import math
import engine


# PHYSICAL CONSTANTS

H = 6.62607015e-34
HBAR = H / (2 * math.pi)
C = 299792458
E_CHARGE = 1.602176634e-19
ELECTRON_MASS = 9.1093837e-31
K_B = 1.380649e-23

FLUX_QUANTUM = H / (2 * E_CHARGE)


# 1. PHOTON ENERGY

def photon_energy(frequency_hz):

    energy = H * engine.check(frequency_hz)

    return {
        "energy_j": energy,
        "energy_ev": energy / E_CHARGE
    }


# 2. PHOTON WAVELENGTH

def photon_wavelength(frequency_hz):

    return C / engine.check(
        frequency_hz, strict=True
    )


# 3. PARTICLE WAVELENGTH

def de_broglie_wavelength(mass_kg, speed_m_s):

    mass = engine.check(mass_kg, strict=True)

    speed = engine.check(
        speed_m_s, strict=True
    )

    if speed > 0.1 * C:
        raise ValueError(
            "Nonrelativistic model limit exceeded"
        )

    return H / (mass * speed)


# 4. QUANTUM HARMONIC OSCILLATOR

def quantum_energy_level(frequency_hz, level):

    frequency = engine.check(
        frequency_hz, strict=True
    )

    if not isinstance(level, int) or level < 0:
        raise ValueError(
            "Level must be a nonnegative integer"
        )

    energy = H * frequency * (level + 0.5)

    return {
        "quantum_level": level,
        "energy_j": energy,
        "energy_ev": energy / E_CHARGE
    }


# 5. THERMAL ENERGY SCALE

def thermal_energy_scale(temperature_k):

    energy = K_B * engine.check(temperature_k)

    return {
        "energy_j": energy,
        "energy_ev": energy / E_CHARGE
    }


# 6. SUPERCONDUCTING MATERIALS

SUPERCONDUCTORS = {
    "YBCO": {
        "critical_temperature_k": 92.0,
        "type": "Type II"
    },
    "Niobium": {
        "critical_temperature_k": 9.2,
        "type": "Type II"
    },
    "MgB2": {
        "critical_temperature_k": 39.0,
        "type": "Type II"
    }
}


# 7. QUANTUM LOCKING SCREENING

def quantum_locking(material, temperature_k,
                    magnetic_field_t):

    temperature = engine.check(temperature_k)
    field = engine.check(magnetic_field_t)

    if material not in SUPERCONDUCTORS:
        raise ValueError("Unknown material")

    record = SUPERCONDUCTORS[material]

    tc = record["critical_temperature_k"]

    return {
        "material": material,
        "temperature_k": temperature,
        "critical_temperature_k": tc,
        "magnetic_field_t": field,
        "below_critical_temperature":
            temperature < tc,
        "magnetic_field_present": field > 0,
        "flux_quantum_wb": FLUX_QUANTUM,
        "superconductor_type": record["type"],
        "locking_confirmed": False,
        "model": "Preliminary screening only",
        "limitation": (
            "Requires critical field, current, "
            "geometry and flux pinning data."
        )
    }


# 8. COMBINED QUANTUM ASSESSMENT

def assess(material, temperature_k,
           magnetic_field_t, frequency_hz):

    return {
        "superconductivity": quantum_locking(
            material,
            temperature_k,
            magnetic_field_t
        ),
        "photon": photon_energy(frequency_hz),
        "thermal": thermal_energy_scale(
            temperature_k
        ),
        "photon_wavelength_m":
            photon_wavelength(frequency_hz),
        "model": "Independent quantum models"
    }