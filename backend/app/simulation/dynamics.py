"""Modele dynamique d'avion simplifie (longitudinal + lateral decouples).

Approximation pedagogique : les coefficients sont lineaires autour
d'un point de croisiere. Suffisant pour valider PID et autopilot.
"""
from __future__ import annotations

import math
import numpy as np

from .aircraft_state import AircraftState


# Constantes physiques
G = 9.80665


class AircraftDynamics:
    """Integration explicite (RK4) du modele 6DOF reduit."""

    def __init__(
        self,
        mass: float = 1200.0,
        wing_area: float = 16.0,
        # Coefficients de stabilite (sans dimension)
        cl_alpha: float = 5.5,
        cl_0: float = 0.25,
        cd_0: float = 0.028,
        cd_k: float = 0.045,
        # Couples de commande / amortissement
        pitch_ctrl_gain: float = 8.0,
        pitch_damp: float = 2.5,
        roll_ctrl_gain: float = 12.0,
        roll_damp: float = 3.5,
        yaw_ctrl_gain: float = 4.0,
        yaw_damp: float = 1.8,
        thrust_max: float = 25000.0,  # N
        rho: float = 1.112,            # kg/m3 a ~1000m
    ) -> None:
        self.mass = mass
        self.wing_area = wing_area
        self.cl_alpha = cl_alpha
        self.cl_0 = cl_0
        self.cd_0 = cd_0
        self.cd_k = cd_k
        self.pitch_ctrl_gain = pitch_ctrl_gain
        self.pitch_damp = pitch_damp
        self.roll_ctrl_gain = roll_ctrl_gain
        self.roll_damp = roll_damp
        self.yaw_ctrl_gain = yaw_ctrl_gain
        self.yaw_damp = yaw_damp
        self.thrust_max = thrust_max
        self.rho = rho

    # ---- Derivees d'etat ---------------------------------------------------
    def derivatives(
        self,
        state: AircraftState,
        wind: np.ndarray,
    ) -> np.ndarray:
        """Retourne dX/dt sous forme vectorielle.

        Vecteur d'etat ordonne :
        [pitch, roll, yaw, p_rate, r_rate, y_rate,
         airspeed, altitude, vs, x, y]
        """
        v = max(state.airspeed, 1.0)
        q = 0.5 * self.rho * v * v  # pression dynamique

        # Force de portance / trainee approximees via assiette
        cl = self.cl_0 + self.cl_alpha * state.pitch
        cd = self.cd_0 + self.cd_k * cl * cl
        lift = q * self.wing_area * cl
        drag = q * self.wing_area * cd
        thrust = self.thrust_max * state.throttle

        # Acceleration verticale : (lift - poids) projetee
        weight = self.mass * G
        # composante verticale de la portance liee au roulis
        vertical_force = lift * math.cos(state.roll) - weight
        vs_dot = vertical_force / self.mass

        # Acceleration longitudinale : poussee - trainee
        v_dot = (thrust - drag) / self.mass

        # Couples de commande (momentums normalises)
        pitch_acc = (
            self.pitch_ctrl_gain * state.elevator
            - self.pitch_damp * state.pitch_rate
        )
        roll_acc = (
            self.roll_ctrl_gain * state.aileron
            - self.roll_damp * state.roll_rate
        )
        # Coordination de virage : un peu de yaw induit par le roll
        yaw_acc = (
            self.yaw_ctrl_gain * state.rudder
            - self.yaw_damp * state.yaw_rate
            + 0.6 * state.roll
        )

        # Perturbations de vent (rad/s additionnels)
        pitch_acc += wind[0]
        roll_acc += wind[1]
        yaw_acc += wind[2]

        return np.array([
            state.pitch_rate,
            state.roll_rate,
            state.yaw_rate,
            pitch_acc,
            roll_acc,
            yaw_acc,
            v_dot,
            state.vertical_speed,
            vs_dot,
            v * math.cos(state.yaw),
            v * math.sin(state.yaw),
        ], dtype=float)

    # ---- Integrateur RK4 ---------------------------------------------------
    def step(
        self,
        state: AircraftState,
        dt: float,
        wind: np.ndarray | None = None,
    ) -> AircraftState:
        if wind is None:
            wind = np.zeros(3)

        x = self._state_to_vec(state)
        k1 = self._deriv_vec(x, state, wind)
        k2 = self._deriv_vec(x + 0.5 * dt * k1, state, wind)
        k3 = self._deriv_vec(x + 0.5 * dt * k2, state, wind)
        k4 = self._deriv_vec(x + dt * k3, state, wind)
        x_new = x + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)

        return self._vec_to_state(x_new, state, dt)

    def _state_to_vec(self, s: AircraftState) -> np.ndarray:
        return np.array([
            s.pitch, s.roll, s.yaw,
            s.pitch_rate, s.roll_rate, s.yaw_rate,
            s.airspeed, s.altitude, s.vertical_speed,
            s.x, s.y,
        ], dtype=float)

    def _deriv_vec(
        self,
        x: np.ndarray,
        ref: AircraftState,
        wind: np.ndarray,
    ) -> np.ndarray:
        # Reconstruit un AircraftState transitoire pour appliquer derivatives
        s = AircraftState(
            pitch=x[0], roll=x[1], yaw=x[2],
            pitch_rate=x[3], roll_rate=x[4], yaw_rate=x[5],
            airspeed=x[6], altitude=x[7], vertical_speed=x[8],
            x=x[9], y=x[10],
            elevator=ref.elevator, aileron=ref.aileron,
            rudder=ref.rudder, throttle=ref.throttle,
            t=ref.t,
        )
        return self.derivatives(s, wind)

    def _vec_to_state(
        self,
        x: np.ndarray,
        ref: AircraftState,
        dt: float,
    ) -> AircraftState:
        # Limites physiques basiques
        pitch = float(np.clip(x[0], -math.radians(60), math.radians(60)))
        roll = float(np.clip(x[1], -math.radians(80), math.radians(80)))
        yaw = float(x[2] % (2 * math.pi))
        airspeed = float(max(x[6], 5.0))
        altitude = float(max(x[7], 0.0))
        return AircraftState(
            pitch=pitch,
            roll=roll,
            yaw=yaw,
            pitch_rate=float(x[3]),
            roll_rate=float(x[4]),
            yaw_rate=float(x[5]),
            airspeed=airspeed,
            altitude=altitude,
            vertical_speed=float(x[8]),
            x=float(x[9]),
            y=float(x[10]),
            elevator=ref.elevator,
            aileron=ref.aileron,
            rudder=ref.rudder,
            throttle=ref.throttle,
            t=ref.t + dt,
        )
