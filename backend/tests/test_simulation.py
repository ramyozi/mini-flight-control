"""Validation simulation + autopilot."""
from __future__ import annotations

import math

from app.simulation.dynamics import AircraftDynamics
from app.simulation.aircraft_state import AircraftState
from app.control.autopilot import Autopilot


def test_aircraft_falls_without_lift():
    dyn = AircraftDynamics()
    s = AircraftState(altitude=1000.0, throttle=0.0, pitch=-0.3)
    for _ in range(100):
        s = dyn.step(s, dt=0.05)
    assert s.altitude < 1000.0


def test_autopilot_holds_altitude():
    dyn = AircraftDynamics()
    ap = Autopilot()
    ap.enabled = True
    ap.set_targets(altitude=1500.0, heading=0.0, airspeed=70.0)

    s = AircraftState(altitude=1000.0, airspeed=70.0)
    dt = 0.05
    for _ in range(2400):  # 120 s
        elev, ail, rud, thr = ap.compute(s, dt)
        s.elevator, s.aileron, s.rudder, s.throttle = elev, ail, rud, thr
        s = dyn.step(s, dt)

    # Apres 2 minutes, l'altitude doit s'approcher de la consigne
    assert abs(s.altitude - 1500.0) < 80.0


def test_autopilot_levels_roll():
    dyn = AircraftDynamics()
    ap = Autopilot()
    ap.enabled = True
    ap.set_targets(altitude=1000.0, heading=0.0, airspeed=70.0)

    s = AircraftState(altitude=1000.0, roll=math.radians(20))
    dt = 0.05
    for _ in range(800):
        elev, ail, rud, thr = ap.compute(s, dt)
        s.elevator, s.aileron, s.rudder, s.throttle = elev, ail, rud, thr
        s = dyn.step(s, dt)
    assert abs(math.degrees(s.roll)) < 8.0
