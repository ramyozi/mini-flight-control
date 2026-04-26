"""Logger circulaire pour la simulation."""
from __future__ import annotations

import csv
import io
import json
import math
from collections import deque
from typing import Deque, Iterable, List

from ..simulation.aircraft_state import AircraftState


class FlightLogger:
    def __init__(self, capacity: int = 5000) -> None:
        self.capacity = capacity
        self._entries: Deque[dict] = deque(maxlen=capacity)

    def record(self, state: AircraftState, autopilot_on: bool) -> None:
        self._entries.append({
            "t": round(state.t, 3),
            "pitch_deg": round(math.degrees(state.pitch), 3),
            "roll_deg": round(math.degrees(state.roll), 3),
            "yaw_deg": round(math.degrees(state.yaw) % 360.0, 3),
            "altitude": round(state.altitude, 2),
            "airspeed": round(state.airspeed, 2),
            "throttle": round(state.throttle, 3),
            "autopilot": autopilot_on,
        })

    def clear(self) -> None:
        self._entries.clear()

    def entries(self) -> List[dict]:
        return list(self._entries)

    def to_json(self) -> str:
        return json.dumps(self.entries(), indent=2)

    def to_csv(self) -> str:
        if not self._entries:
            return ""
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=list(self._entries[0].keys()))
        writer.writeheader()
        writer.writerows(self._entries)
        return buf.getvalue()
