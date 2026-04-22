"""Etat instantane de l'avion (6DOF simplifie)."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Dict
import math


@dataclass
class AircraftState:
    # Attitude (rad)
    pitch: float = 0.0
    roll: float = 0.0
    yaw: float = 0.0

    # Vitesses angulaires (rad/s)
    pitch_rate: float = 0.0
    roll_rate: float = 0.0
    yaw_rate: float = 0.0

    # Vitesse air (m/s) et altitude (m)
    airspeed: float = 70.0
    altitude: float = 1000.0
    vertical_speed: float = 0.0

    # Position horizontale (m), cap (rad)
    x: float = 0.0
    y: float = 0.0

    # Commandes appliquees (-1..1) et poussee (0..1)
    elevator: float = 0.0
    aileron: float = 0.0
    rudder: float = 0.0
    throttle: float = 0.5

    # Horodatage simulation (s)
    t: float = 0.0

    def to_dict(self) -> Dict:
        d = asdict(self)
        # Conversion en degres pour l'IHM
        d["pitch_deg"] = math.degrees(self.pitch)
        d["roll_deg"] = math.degrees(self.roll)
        d["yaw_deg"] = (math.degrees(self.yaw) % 360.0)
        return d
