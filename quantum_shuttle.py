"""Educational models for the Quantum & Neuromorphic Engineering Lab.

No OPU SDK, hardware model, flight qualification, or coupled quantum drive.
All quantities and assumptions are explicit; pure functions require only NumPy.
"""
import math
import numpy as np

OPU_SOURCE = "https://arxiv.org/abs/2611.13840"
ENTANGLEMENT_SOURCE = "https://doi.org/10.1038/s41567-026-03508-9"
BEC_SOURCE = "https://science.nasa.gov/mission/cold-atom-laboratory/"
INTERFEROMETER_SOURCE = "https://doi.org/10.1038/s41467-024-50585-6"


def bec_ground_state(interaction=5.0, tilt=0.0):
    """1D dimensionless GPE ground-state approximation by imaginary time.

    Harmonic oscillator units: length sqrt(hbar/(m*omega)), energy hbar*omega.
    psi normalized to one; g is an effective *dimensionless* coupling.
    V(x)=x^2/2+tilt*x, on a periodic numerical grid with negligible edge density.
    """
    if not (0 <= interaction <= 30 and -3 <= tilt <= 3):
        raise ValueError("Coupling or tilt outside model bounds")
    n, length, dt = 512, 24.0, 0.005
    dx = length/n
    x = (np.arange(n)-n//2)*dx
    k = 2*np.pi*np.fft.fftfreq(n, d=dx)
    potential = x*x/2 + tilt*x
    psi = np.exp(-0.5*(x+tilt)**2)
    psi /= np.sqrt(np.sum(abs(psi)**2)*dx)
    kinetic = np.exp(-dt*k*k/2)
    for _ in range(1400):
        psi = psi*np.exp(-0.5*dt*(potential+interaction*abs(psi)**2))
        psi = np.fft.ifft(kinetic*np.fft.fft(psi))
        psi = psi*np.exp(-0.5*dt*(potential+interaction*abs(psi)**2))
        psi /= np.sqrt(np.sum(abs(psi)**2)*dx)
    density = abs(psi)**2
    mean = float(np.sum(x*density)*dx)
    width = float(np.sqrt(np.sum((x-mean)**2*density)*dx))
    return {"x":x, "density":density, "potential":potential,
            "norm":float(np.sum(density)*dx), "center":mean, "rms_width":width}


def atom_interferometer(acceleration=1e-6, pulse_spacing=.1, wavelength_nm=780., atoms=100000, contrast=.7):
    """Ideal three-pulse light-pulse phase, aligned to effective wavevector.

    The indicated shot noise is an ideal projection-noise scale near midfringe,
    not an instrument sensitivity or navigation accuracy guarantee.
    """
    if not (-.01 <= acceleration <= .01 and .001 <= pulse_spacing <= 1 and
            400 <= wavelength_nm <= 2000 and 100 <= atoms <= 1e8 and .05 <= contrast <= 1):
        raise ValueError("Interferometer input outside model bounds")
    k = 4*math.pi/(wavelength_nm*1e-9)
    scale = k*pulse_spacing**2
    phase = scale*acceleration
    return {"phase_rad":phase, "wrapped_phase_rad":math.atan2(math.sin(phase),math.cos(phase)),
            "fringe_period_m_s2":2*math.pi/scale,
            "ideal_shot_noise_m_s2":1/(contrast*math.sqrt(atoms)*scale)}


def bell_correlations(visibility=0.9):
    """Illustrative two-qubit Bell state mixed with white noise.

    E(delta)=v*cos(2*delta) for abstract analyzer settings; not fitted lab data.
    Smax=2*sqrt(2)*v is the maximum CHSH value for this idealized state.
    """
    if not 0 <= visibility <= 1:
        raise ValueError("Visibility must be within [0,1]")
    deg = np.linspace(0, 180, 181)
    correlation = visibility*np.cos(2*np.deg2rad(deg))
    return {"angle":deg, "correlation":correlation, "chsh_max":2*math.sqrt(2)*visibility}


def shuttle_response(disturbance=0.15, noise=0.03, frequency=1.5, seed=27):
    """One-axis rigid-body attitude toy model, equal actuator limits.

    Baseline: conventional PD. Alternative: PD with a damped oscillator on
    measured angle (a second-order filter), NOT an implementation of Wolf's OPU.
    A torque pulse, shared deterministic measurement noise and saturation are
    included. No spacecraft hardware, sensor fusion or qualification modeled.
    """
    if not (0 <= disturbance <= .6 and 0 <= noise <= .15 and .5 <= frequency <= 4):
        raise ValueError("Control inputs outside bounds")
    dt, inertia, max_torque = .01, 1., .6
    t = np.arange(0, 12+dt/2, dt)
    rng = np.random.default_rng(seed)
    measurement_noise = rng.normal(0, noise, len(t))
    pulse = np.where((t>=2)&(t<3),disturbance,0.)
    results = {"time":t, "external_torque":pulse}
    for kind in ("baseline","oscillator"):
        angle, rate, state, velocity = .1, 0., .1, 0.
        angles, commands = np.zeros(len(t)), np.zeros(len(t))
        wn = 2*math.pi*frequency
        for i in range(len(t)):
            measured = angle+measurement_noise[i]
            if kind == "oscillator":
                velocity += dt*(wn*wn*(measured-state)-2*.85*wn*velocity)
                state += dt*velocity
                feedback = state
            else:
                feedback = measured
            torque = float(np.clip(-1.8*feedback-2.1*rate,-max_torque,max_torque))
            angles[i], commands[i] = angle, torque
            rate += dt*(torque+pulse[i])/inertia
            angle += dt*rate
        results[kind] = {"angle_rad":angles, "command_nm":commands,
                         "rms_deg":float(np.degrees(np.sqrt(np.mean(angles[t>=2]**2)))),
                         "total_effort_nm_s":float(np.sum(abs(commands))*dt)}
    return results
