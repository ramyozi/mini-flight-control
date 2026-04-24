"""Controleur d'attitude : pilote pitch / roll / yaw via 3 PID."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Tuple

from .pid import PIDController
from ..simulation.aircraft_state import AircraftState


@dataclass
class AttitudeController:
    pitch: PIDController = field(default_factory=lambda: PIDController(
        kp=1.4, ki=0.05, kd=0.6))
    roll: PIDController = field(default_factory=lambda: PIDController(
        kp=1.6, ki=0.02, kd=0.45))
    yaw: PIDController = field(default_factory=lambda: PIDController(
        kp=0.8, ki=0.0, kd=0.25))

    def reset(self) -> None:
        self.pitch.reset()
        self.roll.reset()
        self.yaw.reset()

    def update(
        self,
        state: AircraftState,
        target_pitch: float,
        target_roll: float,
        target_yaw_rate: float,
        dt: float,
    ) -> Tuple[float, float, float]:
        elevator = self.pitch.update(target_pitch, state.pitch, dt)
        aileron = self.roll.update(target_roll, state.roll, dt)
        rudder = self.yaw.update(target_yaw_rate, state.yaw_rate, dt)
        return elevator, aileron, rudder
