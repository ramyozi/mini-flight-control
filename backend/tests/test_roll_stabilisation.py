"""Regression : la stabilisation roll ne doit plus osciller sous perturbations."""
from __future__ import annotations

import math

from app.simulation.dynamics import AircraftDynamics
from app.simulation.aircraft_state import AircraftState
from app.simulation.disturbances import WindModel
from app.control.autopilot import Autopilot


def test_roll_no_oscillation_under_disturbance():
    dyn = AircraftDynamics()
    wind = WindModel(intensity=0.5, seed=42)
    ap = Autopilot()
    ap.enabled = True
    ap.set_targets(altitude=1000.0, heading=0.0, airspeed=70.0)

    s = AircraftState(altitude=1000.0, airspeed=70.0)
    dt = 0.05
    rolls = []
    for _ in range(2000):  # 100 s
        elev, ail, rud, thr = ap.compute(s, dt)
        s.elevator, s.aileron, s.rudder, s.throttle = elev, ail, rud, thr
        s = dyn.step(s, dt, wind.sample(dt))
        rolls.append(math.degrees(s.roll))

    # On verifie que sur les 30 dernieres secondes le roll RMS reste maitrise
    settled = rolls[-600:]
    rms = math.sqrt(sum(r * r for r in settled) / len(settled))
    assert rms < 12.0, f"roll RMS trop eleve : {rms:.2f}"
