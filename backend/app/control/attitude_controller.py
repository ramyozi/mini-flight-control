"""Controleur d'attitude : pilote pitch / roll / yaw via 3 PID."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Tuple

from .pid import PIDController
from ..simulation.aircraft_state import AircraftState


@dataclass
class AttitudeController:
    # Gains retunes apres correctif stabilisation roll : kp un peu plus
    # eleve, kd diminue car amortissement direct via roll_rate.
    pitch: PIDController = field(default_factory=lambda: PIDController(
        kp=1.4, ki=0.05, kd=0.6))
    roll: PIDController = field(default_factory=lambda: PIDController(
        kp=2.0, ki=0.02, kd=0.25))
    yaw: PIDController = field(default_factory=lambda: PIDController(
        kp=0.8, ki=0.0, kd=0.25))

    # Amortissement directionnel sur la vitesse angulaire roll
    # (evite l'oscillation observee sous perturbations >40%)
    roll_rate_damping: float = 0.6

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

        aileron_pid = self.roll.update(target_roll, state.roll, dt)
        # Terme d'amortissement explicite : freine la rotation roll
        aileron = aileron_pid - self.roll_rate_damping * state.roll_rate
        if aileron > 1.0:
            aileron = 1.0
        elif aileron < -1.0:
            aileron = -1.0

        rudder = self.yaw.update(target_yaw_rate, state.yaw_rate, dt)
        return elevator, aileron, rudder
