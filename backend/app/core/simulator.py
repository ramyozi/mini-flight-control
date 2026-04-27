"""Boucle de simulation : orchestration physique + autopilot + logs."""
from __future__ import annotations

import asyncio
import math
import time
from dataclasses import dataclass, field
from typing import Optional

from ..simulation.aircraft_state import AircraftState
from ..simulation.dynamics import AircraftDynamics
from ..simulation.disturbances import WindModel
from ..control.autopilot import Autopilot
from .logger import FlightLogger


@dataclass
class FlightSimulator:
    dt: float = 0.02  # 50 Hz
    state: AircraftState = field(default_factory=AircraftState)
    dynamics: AircraftDynamics = field(default_factory=AircraftDynamics)
    wind: WindModel = field(default_factory=WindModel)
    autopilot: Autopilot = field(default_factory=Autopilot)
    logger: FlightLogger = field(default_factory=FlightLogger)
    running: bool = True

    _lock: asyncio.Lock = field(default_factory=asyncio.Lock)

    # ---- Commandes externes -----------------------------------------------
    async def set_command(
        self,
        elevator: float | None = None,
        aileron: float | None = None,
        rudder: float | None = None,
        throttle: float | None = None,
    ) -> None:
        async with self._lock:
            if elevator is not None:
                self.state.elevator = max(-1.0, min(1.0, float(elevator)))
            if aileron is not None:
                self.state.aileron = max(-1.0, min(1.0, float(aileron)))
            if rudder is not None:
                self.state.rudder = max(-1.0, min(1.0, float(rudder)))
            if throttle is not None:
                self.state.throttle = max(0.0, min(1.0, float(throttle)))

    async def set_autopilot(
        self,
        enabled: Optional[bool] = None,
        altitude: Optional[float] = None,
        heading_deg: Optional[float] = None,
        airspeed: Optional[float] = None,
    ) -> None:
        async with self._lock:
            if enabled is not None:
                self.autopilot.enabled = bool(enabled)
                if enabled:
                    self.autopilot.reset()
            heading_rad = (
                math.radians(heading_deg) if heading_deg is not None else None
            )
            self.autopilot.set_targets(
                altitude=altitude,
                heading=heading_rad,
                airspeed=airspeed,
            )

    async def set_disturbance(self, intensity: float) -> None:
        async with self._lock:
            self.wind.set_intensity(intensity)

    async def reset(self) -> None:
        async with self._lock:
            self.state = AircraftState()
            self.autopilot.reset()
            self.logger.clear()

    # ---- Tick simulation --------------------------------------------------
    def step(self) -> AircraftState:
        # Autopilot ecrase les commandes manuelles si actif
        if self.autopilot.enabled:
            elev, ail, rud, thr = self.autopilot.compute(self.state, self.dt)
            self.state.elevator = elev
            self.state.aileron = ail
            self.state.rudder = rud
            self.state.throttle = thr

        wind = self.wind.sample(self.dt)
        self.state = self.dynamics.step(self.state, self.dt, wind)
        self.logger.record(self.state, self.autopilot.enabled)
        return self.state

    async def run_loop(self) -> None:
        """Boucle temps reel : tick toutes les `dt` secondes."""
        next_tick = time.perf_counter()
        while self.running:
            async with self._lock:
                self.step()
            next_tick += self.dt
            sleep = next_tick - time.perf_counter()
            if sleep > 0:
                await asyncio.sleep(sleep)
            else:
                # On a pris du retard : on resync sans accumuler
                next_tick = time.perf_counter()
