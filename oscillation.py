"""Materia - Oscillation and Resonance Laboratory.

Independent educational scientific models.
"""

import math
import engine


# 1. NATURAL FREQUENCY

def natural_frequency(mass_kg, stiffness_n_m):

    m = engine.check(mass_kg, strict=True)
    k = engine.check(stiffness_n_m, strict=True)

    return math.sqrt(k / m) / (2 * math.pi)


# 2. OSCILLATION PERIOD

def period(frequency_hz):

    return 1 / engine.check(
        frequency_hz, strict=True
    )


# 3. WAVE VELOCITY

def wave_velocity(frequency_hz, wavelength_m):

    return (
        engine.check(frequency_hz)
        * engine.check(wavelength_m)
    )


# 4. MECHANICAL WAVELENGTH

def mechanical_wavelength(speed_m_s, frequency_hz):

    return (
        engine.check(speed_m_s)
        / engine.check(frequency_hz, strict=True)
    )


# 5. DAMPING RATIO

def damping_ratio(mass_kg, stiffness_n_m,
                  damping_ns_m):

    m = engine.check(mass_kg, strict=True)
    k = engine.check(stiffness_n_m, strict=True)
    c = engine.check(damping_ns_m)

    return c / (2 * math.sqrt(k * m))


# 6. RESONANCE RESPONSE

def resonance_response(
        natural_hz,
        driving_hz,
        damping):

    fn = engine.check(natural_hz, strict=True)
    fd = engine.check(driving_hz)
    z = engine.check(damping)

    ratio = fd / fn

    denominator = math.sqrt(
        (1 - ratio ** 2) ** 2
        + (2 * z * ratio) ** 2
    )

    amplification = (
        None if denominator == 0
        else 1 / denominator
    )

    return {
        "natural_frequency_hz": fn,
        "driving_frequency_hz": fd,
        "frequency_ratio": ratio,
        "damping_ratio": z,
        "amplification": amplification,
        "near_natural_frequency":
            abs(ratio - 1) <= 0.1,
        "ideal_singularity": denominator == 0
    }


# 7. VIBRATION ENERGY

def vibration_energy(stiffness_n_m, amplitude_m):

    return (
        0.5
        * engine.check(stiffness_n_m)
        * engine.check(amplitude_m) ** 2
    )


# 8. DAMPED OSCILLATION SIMULATION

def simulate(
        frequency_hz,
        amplitude_mm,
        decay_s_inv):

    return engine.oscillator(
        frequency_hz,
        amplitude_mm,
        decay_s_inv
    )


# 9. COMBINED VIBRATION ASSESSMENT

def assess(
        mass_kg,
        stiffness_n_m,
        damping_ns_m,
        driving_hz,
        amplitude_m):

    fn = natural_frequency(
        mass_kg, stiffness_n_m
    )

    z = damping_ratio(
        mass_kg,
        stiffness_n_m,
        damping_ns_m
    )

    return {
        "natural_frequency_hz": fn,
        "period_s": period(fn),
        "damping_ratio": z,
        "elastic_energy_j": vibration_energy(
            stiffness_n_m, amplitude_m
        ),
        "resonance": resonance_response(
            fn, driving_hz, z
        ),
        "model": "Linear spring-mass-damper"
    }