"""Autopilot multi-modes : maintien d'altitude, de cap et de vitesse.

Cascade externe (altitude/cap/vitesse) -> setpoints d'attitude
qui alimentent l'AttitudeController interne.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Tuple

from .pid import PIDController
from .attitude_controller import AttitudeController
from ..simulation.aircraft_state import AircraftState


def _wrap_angle(a: float) -> float:
    while a > math.pi:
        a -= 2 * math.pi
    while a < -math.pi:
        a += 2 * math.pi
    return a


@dataclass
class AutopilotTargets:
    altitude: float = 1000.0       # m
    heading: float = 0.0           # rad
    airspeed: float = 70.0         # m/s


@dataclass
class Autopilot:
    enabled: bool = False
    targets: AutopilotTargets = field(default_factory=AutopilotTargets)
    attitude: AttitudeController = field(default_factory=AttitudeController)

    # Boucles externes -> generation de setpoints d'attitude
    altitude_pid: PIDController = field(default_factory=lambda: PIDController(
        kp=0.025, ki=0.002, kd=0.04,
        out_min=-math.radians(15), out_max=math.radians(15)))
    heading_pid: PIDController = field(default_factory=lambda: PIDController(
        kp=1.2, ki=0.0, kd=0.2,
        out_min=-math.radians(30), out_max=math.radians(30)))
    speed_pid: PIDController = field(default_factory=lambda: PIDController(
        kp=0.04, ki=0.01, kd=0.0,
        out_min=0.0, out_max=1.0))

    def reset(self) -> None:
        self.attitude.reset()
        self.altitude_pid.reset()
        self.heading_pid.reset()
        self.speed_pid.reset()

    def set_targets(
        self,
        altitude: float | None = None,
        heading: float | None = None,
        airspeed: float | None = None,
    ) -> None:
        if altitude is not None:
            self.targets.altitude = float(altitude)
        if heading is not None:
            self.targets.heading = float(heading) % (2 * math.pi)
        if airspeed is not None:
            self.targets.airspeed = float(airspeed)

    def compute(
        self,
        state: AircraftState,
        dt: float,
    ) -> Tuple[float, float, float, float]:
        """Retourne (elevator, aileron, rudder, throttle)."""
        if not self.enabled:
            return state.elevator, state.aileron, state.rudder, state.throttle

        # Boucle altitude -> consigne de pitch
        target_pitch = self.altitude_pid.update(
            self.targets.altitude, state.altitude, dt)

        # Boucle cap -> consigne de roll (limitee a 25 deg)
        heading_error = _wrap_angle(self.targets.heading - state.yaw)
        # PID sur l'erreur deja calculee : on ruse en passant 0 / -error
        target_roll = self.heading_pid.update(0.0, -heading_error, dt)
        target_roll = max(min(target_roll, math.radians(25)),
                          -math.radians(25))

        # Boucle vitesse -> throttle
        throttle = self.speed_pid.update(
            self.targets.airspeed, state.airspeed, dt)

        # Boucle interne d'attitude
        elevator, aileron, rudder = self.attitude.update(
            state, target_pitch, target_roll, target_yaw_rate=0.0, dt=dt)

        return elevator, aileron, rudder, throttle
