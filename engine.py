"""Materia - Independent Scientific Engine.

Educational scientific models.
SI units unless otherwise specified.
"""

import math


def check(x, low=0, high=math.inf, strict=False):
    if (
        not math.isfinite(x)
        or x < low
        or x > high
        or (strict and x == low)
    ):
        raise ValueError("Input outside model domain")
    return x


# 1. MASS, DENSITY AND GRAVITY

def mass_weight(density_kg_m3, volume_l, gravity_m_s2):
    m = check(density_kg_m3) * check(volume_l) / 1000

    return {
        "mass_kg": m,
        "weight_n": m * check(gravity_m_s2)
    }


def weight(mass_kg, gravity_m_s2):
    return check(mass_kg) * check(gravity_m_s2)


# 2. MATERIAL MIXTURES

def mixture_density(density_a, density_b, fraction_a):
    f = check(fraction_a, 0, 1)

    return (
        f * check(density_a)
        + (1 - f) * check(density_b)
    )


# 3. GAS BEHAVIOR

def relative_gas_density(pressure_kpa, temperature_k):
    return (
        check(pressure_kpa)
        / 101
        * 293
        / check(temperature_k, strict=True)
    )


# 4. OSCILLATION AND VIBRATION

def oscillator(frequency_hz, amplitude_mm, decay_s_inv):
    f = check(frequency_hz, strict=True)
    a = check(amplitude_mm)
    d = check(decay_s_inv)

    if f > 10:
        raise ValueError(
            "Frequency exceeds sampling model limit of 10 Hz"
        )

    t = [i / 200 for i in range(1001)]

    return {
        "time_s": t,
        "displacement_mm": [
            a * math.exp(-d * x)
            * math.cos(2 * math.pi * f * x)
            for x in t
        ],
        "period_s": 1 / f
    }


# 5. THERMAL RADIATION

def radiation(
    surface_k,
    surroundings_k,
    emissivity,
    area_m2
):
    return (
        check(emissivity, 0, 1)
        * 5.670374419e-8
        * check(area_m2)
        * (
            check(surface_k) ** 4
            - check(surroundings_k) ** 4
        )
    )


# 6. MAGNETIC FIELD ENERGY

def magnetic_energy(field_t):
    return check(field_t) ** 2 / (
        2 * 4 * math.pi * 1e-7
    )


# 7. PARTICLE NUMBER DENSITY

def particle_density(pressure_pa, temperature_k):
    return check(pressure_pa) / (
        1.380649e-23
        * check(temperature_k, strict=True)
    )


# 8. ELECTROMAGNETIC WAVES

def wavelength(frequency_hz):
    return 299792458 / check(
        frequency_hz,
        strict=True
    )


# 9. MATERIAL PROCUREMENT COST

def cost(quantity_kg, price_per_kg, shipping):
    return (
        check(quantity_kg) * check(price_per_kg)
        + check(shipping)
    )


# 10. QUANTUM MATERIALS

def superconductivity(material, temperature_k):

    critical_temperatures = {
        "YBCO": 92.0,
        "Niobium": 9.2,
        "MgB2": 39.0
    }

    tc = critical_temperatures[material]

    return {
        "nominal_tc_k": tc,
        "below_nominal_tc": check(temperature_k) < tc,
        "levitation_predicted": False,
        "limitation": (
            "Temperature screening only; "
            "field, current, geometry and "
            "pinning data required."
        )
    }