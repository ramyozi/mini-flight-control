"""Validation minimale du PID."""
from __future__ import annotations

import math

from app.control.pid import PIDController


def test_proportional_response():
    pid = PIDController(kp=2.0, ki=0.0, kd=0.0, out_min=-10.0, out_max=10.0)
    out = pid.update(setpoint=1.0, measured=0.0, dt=0.01)
    assert math.isclose(out, 2.0, abs_tol=1e-6)


def test_output_saturation():
    pid = PIDController(kp=100.0, out_min=-1.0, out_max=1.0)
    out = pid.update(setpoint=10.0, measured=0.0, dt=0.01)
    assert out == 1.0


def test_anti_windup_does_not_blow_up():
    pid = PIDController(kp=1.0, ki=10.0, out_min=-1.0, out_max=1.0)
    for _ in range(500):
        pid.update(setpoint=10.0, measured=0.0, dt=0.02)
    # Apres 10 s a saturation, l'integrale ne doit pas exploser
    assert abs(pid.integral) < 5.0


def test_pid_reaches_setpoint_first_order():
    """PID applique a un systeme du 1er ordre converge vers le setpoint."""
    pid = PIDController(kp=2.0, ki=1.5, kd=0.1, out_min=-5.0, out_max=5.0)
    y = 0.0
    setpoint = 1.0
    dt = 0.02
    for _ in range(500):
        u = pid.update(setpoint, y, dt)
        # systeme : tau*y' + y = u, tau=0.5
        y += dt * (u - y) / 0.5
    assert abs(y - setpoint) < 0.05


def test_reset_clears_state():
    pid = PIDController(kp=1.0, ki=1.0, kd=1.0)
    for _ in range(20):
        pid.update(1.0, 0.0, 0.05)
    pid.reset()
    assert pid.integral == 0.0
    assert pid.prev_error == 0.0
    assert pid.last_output == 0.0
