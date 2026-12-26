"""Streamlit UI for the quantum research and shuttle demonstrator."""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from quantum_shuttle import (bec_ground_state, atom_interferometer, bell_correlations,
                             shuttle_response, OPU_SOURCE, ENTANGLEMENT_SOURCE,
                             BEC_SOURCE, INTERFEROMETER_SOURCE)

LAB = "Quantum-neuromorphic engineering"
MATERIA_URL = "https://materia-global.streamlit.app/"
STUDIO_URL = "https://studio-hosted-preview.onrender.com/"

def line_chart(x, columns, x_label, y_label, key, t):
    fig = go.Figure()
    colors = ["#22d3ee", "#c084fc", "#fbbf24"]
    for i, (label, y) in enumerate(columns):
        fig.add_trace(go.Scatter(x=x, y=y, name=t(label), mode="lines",
                                line=dict(color=colors[i], width=2.5)))
    fig.update_layout(template="plotly_dark", height=340, margin=dict(l=20,r=20,t=20,b=15),
                      xaxis_title=t(x_label), yaxis_title=t(y_label),
                      legend=dict(orientation="h",y=1.14), hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True, key=key)

def architecture(t):
    # A real information flow, not a claim of physical quantum coupling.
    fig = go.Figure()
    nodes = [
        (0,2.5,"Bose–Einstein condensate","Matter-wave sensing","#22d3ee"),
        (0,1.5,"Electron–photon entanglement","Research instrument","#c084fc"),
        (0,.5,"Conventional sensors","Attitude and acceleration","#94a3b8"),
        (2,2.5,"Measurement electronics","Classical readout","#22d3ee"),
        (2,1.5,"Experimental data","Not propulsion","#c084fc"),
        (2,.5,"Sensor fusion","State estimate","#94a3b8"),
        (4,.5,"Reflex controller","OPU-inspired study","#34d399"),
        (6,.5,"Flight computers","Safety and supervision","#fbbf24"),
        (8,.5,"Actuators","Independent propulsion","#fbbf24"),
    ]
    for a,b in [(0,3),(1,4),(2,5),(3,5),(5,6),(6,7),(7,8)]:
        x,y,*_=nodes[a]; x2,y2,*_=nodes[b]
        fig.add_annotation(x=x2-.32 if x2>x else x2,y=y2+(.14 if y2<y else 0),
                           ax=x+.32 if x2>x else x,ay=y-(.14 if y2<y else 0),
                           xref="x",yref="y",axref="x",ayref="y",showarrow=True,
                           arrowhead=2,arrowcolor="#94a3b8",arrowsize=1,arrowwidth=1.5)
    for x,y,label,detail,color in nodes:
        fig.add_trace(go.Scatter(x=[x],y=[y],mode="markers+text",marker=dict(size=33,color=color,
            line=dict(color="#0f172a",width=2)),text=[t(label)],textposition="top center",
            textfont=dict(size=12),customdata=[t(detail)],hovertemplate="%{text}<br>%{customdata}<extra></extra>",
            showlegend=False))
    fig.update_layout(template="plotly_dark",height=380,margin=dict(l=15,r=15,t=20,b=10),
                      xaxis=dict(range=[-1.2,9.2],visible=False,fixedrange=True),
                      yaxis=dict(range=[-.1,3.2],visible=False,fixedrange=True))
    st.plotly_chart(fig,use_container_width=True,key="quantum_architecture",
                    config={"toImageButtonOptions":{"filename":"quantum_shuttle_architecture","scale":3}})
    st.caption(t("Arrows show ordinary information flow. Entanglement research is a separate instrument; it is not part of the demonstrated flight control loop."))

def evidence(t):
    st.subheader(t("Research foundations and spacecraft potential"))
    for name, status, established, potential, source in [
      ("Bose–Einstein condensate (BEC)", "Demonstrated in orbit",
       "NASA's Cold Atom Lab has produced ultracold condensates on the ISS.",
       "Atom interferometry may support precision inertial sensing and gravity mapping.", BEC_SOURCE),
      ("Electron–photon entanglement", "Laboratory demonstration",
       "A 2026 Nature Physics study demonstrated entanglement of a free electron and a photon.",
       "Research into quantum microscopy, spectroscopy and information interfaces.", ENTANGLEMENT_SOURCE),
      ("Oscillatory Processing Unit (OPU)", "Research preprint",
       "Wolf's November 2026 preprint reports configured oscillatory synthetic-neuron circuits and closed-loop decisions with fixed weights.",
       "Investigate distributed reflex control. No spacecraft OPU is validated.", OPU_SOURCE)]:
        with st.container(border=True):
            st.markdown("**"+t(name)+"**")
            st.caption(t(status))
            st.write(t(established))
            st.write(t(potential))
            st.link_button(t("Original research"),source)

def bec_panel(t, prefix):
    st.subheader(t("Bose–Einstein condensate: matter-wave analysis"))
    st.latex(r"i\hbar\frac{\partial\psi}{\partial t}=\left[-\frac{\hbar^2}{2m}\nabla^2+V+g|\psi|^2\right]\psi")
    st.caption(t("Gross–Pitaevskii equation: a mean-field model of a dilute condensate. In the example below, lengths, energies and interaction strength are dimensionless harmonic-trap units."))
    a,b=st.columns(2)
    g=a.slider(t("Repulsive interaction strength (dimensionless)"),0.,30.,5.,.5,key=prefix+"g")
    tilt=b.slider(t("External potential tilt (dimensionless)"),-3.,3.,0.,.1,key=prefix+"tilt")
    value=bec_ground_state(g,tilt)
    line_chart(value["x"],[("Probability density",value["density"])],"Position (oscillator units)","Density",prefix+"bec_plot",t)
    a,b,c=st.columns(3)
    a.metric(t("Probability normalization"),f'{value["norm"]:.4f}')
    b.metric(t("Cloud center"),f'{value["center"]:.3f}')
    c.metric(t("RMS width"),f'{value["rms_width"]:.3f}')
    st.caption(t("Numerical ground-state approximation in a one-dimensional tilted harmonic trap. Higher repulsion generally broadens the cloud. Tilt shifts its center; it does not cancel gravity."))
    st.subheader(t("Ideal atom interferometer"))
    st.latex(r"\Delta\phi=k_{\rm eff}aT^2,\qquad k_{\rm eff}=4\pi/\lambda")
    a,b=st.columns(2)
    acceleration=a.slider(t("Acceleration along measurement axis (µm/s²)"),-100.,100.,1.,.5,key=prefix+"acc")*1e-6
    pulse=b.slider(t("Pulse separation (ms)"),10,1000,100,10,key=prefix+"pulse")*1e-3
    a,b=st.columns(2)
    atoms=a.slider(t("Detected atoms"),100,1000000,100000,100,key=prefix+"atoms")
    contrast=b.slider(t("Fringe contrast"),.05,1.,.7,.05,key=prefix+"contrast")
    p=atom_interferometer(acceleration,pulse,780.,atoms,contrast)
    a,b,c=st.columns(3)
    a.metric(t("Phase (rad)"),f'{p["phase_rad"]:.4g}')
    b.metric(t("Wrapped phase (rad)"),f'{p["wrapped_phase_rad"]:.4g}')
    c.metric(t("Ideal shot-noise scale (m/s²)"),f'{p["ideal_shot_noise_m_s2"]:.2e}')
    st.caption(t("Assumes aligned 780 nm counterpropagating light pulses and ideal mid-fringe readout. Phase is periodic; ambiguity, vibration, rotation and technical noise limit actual sensors."))
    st.link_button(t("Space-based atom interferometry research"),INTERFEROMETER_SOURCE)

def photon_panel(t,prefix):
    st.subheader(t("Electron–photon entanglement"))
    st.latex(r"|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt{2}")
    st.caption(t("Illustrative two-qubit state: electron path and photon polarization. This is a conceptual Bell-state model, not a reconstruction of the reported experiment."))
    v=st.slider(t("Ideal-state visibility"),0.,1.,.9,.05,key=prefix+"visibility")
    p=bell_correlations(v)
    line_chart(p["angle"],[("Ideal correlation",p["correlation"])],"Analyzer angle difference (degrees)","Correlation",prefix+"bell_plot",t)
    a,b=st.columns(2)
    a.metric(t("Ideal maximum CHSH value"),f'{p["chsh_max"]:.3f}')
    b.metric(t("Classical CHSH bound"),"2")
    st.write(t("Model exceeds the classical CHSH bound." if p["chsh_max"]>2 else
               "Model does not exceed the classical CHSH bound."))
    st.caption(t("No instantaneous signaling, antigravity or energy generation is implied. A real experiment needs measurement settings, uncertainty estimates and statistical validation."))

def control_panel(t):
    st.subheader(t("OPU-inspired shuttle control"))
    st.caption(t("Compare a conventional proportional-derivative controller with a damped-oscillator sensory filter. Both use the same actuator limit, disturbance and noisy angle measurements. The filter is an educational analogy, not the actual OPU architecture or a benchmark of OPU hardware."))
    st.latex(r"I\ddot\theta=\tau+\tau_d,\qquad \ddot z+2\zeta\omega\dot z+\omega^2z=\omega^2\theta_{\rm measured}")
    a,b,c=st.columns(3)
    torque=a.slider(t("Disturbance torque (N·m)"),0.,.60,.15,.05,key="quantum_torque")
    noise=b.slider(t("Angle measurement noise (rad RMS)"),0.,.15,.03,.01,key="quantum_noise")
    frequency=c.slider(t("Filter natural frequency (Hz)"),.5,4.,1.5,.25,key="quantum_freq")
    s=shuttle_response(torque,noise,frequency)
    line_chart(s["time"],[("Conventional PD",s["baseline"]["angle_rad"]*57.2957795),
                         ("Oscillator-filtered PD",s["oscillator"]["angle_rad"]*57.2957795)],
               "Time (s)","Attitude error (degrees)","quantum_attitude",t)
    line_chart(s["time"],[("Conventional PD",s["baseline"]["command_nm"]),
                         ("Oscillator-filtered PD",s["oscillator"]["command_nm"]),
                         ("External disturbance",s["external_torque"])],
               "Time (s)","Torque (N·m)","quantum_torque_plot",t)
    st.dataframe(pd.DataFrame([{
        t("Controller"):t(label),t("RMS error after disturbance (degrees)"):round(s[k]["rms_deg"],4),
        t("Integrated absolute torque (N·m·s)"):round(s[k]["total_effort_nm_s"],4)}
        for k,label in [("baseline","Conventional PD"),("oscillator","Oscillator-filtered PD")]]),
        hide_index=True,use_container_width=True)
    st.caption(t("The model uses a unit inertia, a one-second disturbance at t=2 s and saturated actuators. Lower torque integral is not equivalent to measured energy savings. Performance may improve or worsen with settings."))
    csv=pd.DataFrame({"time_s":s["time"],"external_torque_nm":s["external_torque"],
        "baseline_angle_rad":s["baseline"]["angle_rad"],"oscillator_angle_rad":s["oscillator"]["angle_rad"],
        "baseline_command_nm":s["baseline"]["command_nm"],"oscillator_command_nm":s["oscillator"]["command_nm"]})
    st.download_button(t("Download control simulation CSV"),csv.to_csv(index=False),
                       "shuttle_control_simulation.csv","text/csv",key="quantum_control_csv")

def render_studio(t,language_url=lambda url:url):
    st.header(t("Quantum Matter, Photonics & Neuromorphic Engineering Laboratory"))
    st.info(t("Concept research only. The three technologies do not yet form a validated integrated spacecraft; propulsion, flight software, thermal control and certification remain separate."))
    st.link_button(t("Open Materia quantum research"),language_url(MATERIA_URL))
    evidence(t)
    architecture(t)
    choice=st.radio(t("Choose research model"),["Bose–Einstein condensate","Electron–photon entanglement","Shuttle control comparison"],
                    format_func=t,horizontal=True,key="quantum_studio_model")
    if choice=="Bose–Einstein condensate": bec_panel(t,"studio_q_")
    elif choice=="Electron–photon entanglement": photon_panel(t,"studio_q_")
    else: control_panel(t)

def render_materia(t,language_url=lambda url:url):
    st.subheader(t("Quantum matter and light"))
    st.caption(t("Interactive educational models of condensates and light–matter correlations. Studio explores proposed engineering applications."))
    st.link_button(t("Open Studio engineering"),language_url(STUDIO_URL))
    choice=st.radio(t("Choose research model"),["Bose–Einstein condensate","Electron–photon entanglement"],
                    horizontal=True,format_func=t,key="quantum_materia_model")
    if choice=="Bose–Einstein condensate":
        st.link_button(t("NASA Cold Atom Laboratory"),BEC_SOURCE)
        bec_panel(t,"materia_q_")
    else:
        st.link_button(t("Original research"),ENTANGLEMENT_SOURCE)
        photon_panel(t,"materia_q_")
