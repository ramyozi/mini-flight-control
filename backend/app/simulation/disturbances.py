"""Modeles de perturbations atmospheriques."""
from __future__ import annotations

import math
import numpy as np


class WindModel:
    """Vent stochastique : composante moyenne + rafales (Dryden simplifie)."""

    def __init__(
        self,
        intensity: float = 0.0,  # 0..1
        seed: int | None = None,
    ) -> None:
        self.intensity = float(np.clip(intensity, 0.0, 1.0))
        self._rng = np.random.default_rng(seed)
        self._state = np.zeros(3)

    def set_intensity(self, value: float) -> None:
        self.intensity = float(np.clip(value, 0.0, 1.0))

    def sample(self, dt: float) -> np.ndarray:
        """Renvoie [delta_pitch_acc, delta_roll_acc, delta_yaw_acc] (rad/s2)."""
        if self.intensity <= 1e-6:
            self._state *= 0.0
            return self._state.copy()

        # Filtre du 1er ordre + bruit blanc -> rafales correlees
        tau = 0.5
        sigma = 0.6 * self.intensity
        noise = self._rng.normal(0.0, sigma, size=3)
        self._state += dt * (-self._state / tau + noise / tau)
        return self._state.copy()
