"""Controleur PID generique avec anti-windup et derivation filtree."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class PIDController:
    kp: float = 1.0
    ki: float = 0.0
    kd: float = 0.0

    # Limites de sortie (saturation actionneur)
    out_min: float = -1.0
    out_max: float = 1.0

    # Filtre passe-bas sur la derivee (0 = pas de filtre, 1 = bloque)
    d_filter: float = 0.2

    # Etat interne
    integral: float = 0.0
    prev_error: float = 0.0
    prev_derivative: float = 0.0
    last_output: float = 0.0

    def reset(self) -> None:
        self.integral = 0.0
        self.prev_error = 0.0
        self.prev_derivative = 0.0
        self.last_output = 0.0

    def set_gains(self, kp: float, ki: float, kd: float) -> None:
        self.kp = float(kp)
        self.ki = float(ki)
        self.kd = float(kd)

    def update(self, setpoint: float, measured: float, dt: float) -> float:
        if dt <= 0.0:
            return self.last_output

        error = setpoint - measured

        # Terme proportionnel
        p_term = self.kp * error

        # Terme derive (filtre)
        raw_d = (error - self.prev_error) / dt
        d = (1.0 - self.d_filter) * raw_d + self.d_filter * self.prev_derivative
        d_term = self.kd * d

        # Terme integral candidat
        candidate_i = self.integral + self.ki * error * dt
        unsat = p_term + candidate_i + d_term

        # Anti-windup par clamping conditionnel : on n'integre que si
        # la sortie n'est pas saturee dans la direction de l'erreur.
        saturated_high = unsat > self.out_max and error > 0
        saturated_low = unsat < self.out_min and error < 0
        if not (saturated_high or saturated_low):
            self.integral = candidate_i

        output = p_term + self.integral + d_term
        if output > self.out_max:
            output = self.out_max
        elif output < self.out_min:
            output = self.out_min

        self.prev_error = error
        self.prev_derivative = d
        self.last_output = output
        return output
