"""Schemas Pydantic exposes par l'API."""
from __future__ import annotations

from typing import Literal, Optional
from pydantic import BaseModel, Field


class ControlCommand(BaseModel):
    elevator: float = Field(0.0, ge=-1.0, le=1.0)
    aileron: float = Field(0.0, ge=-1.0, le=1.0)
    rudder: float = Field(0.0, ge=-1.0, le=1.0)
    throttle: float = Field(0.5, ge=0.0, le=1.0)


class PIDGains(BaseModel):
    axis: Literal["pitch", "roll", "yaw", "altitude", "heading", "speed"]
    kp: float
    ki: float
    kd: float


class AutopilotConfig(BaseModel):
    enabled: bool = False
    altitude: Optional[float] = None
    heading_deg: Optional[float] = None
    airspeed: Optional[float] = None


class DisturbanceConfig(BaseModel):
    intensity: float = Field(0.0, ge=0.0, le=1.0)


class SimulationConfig(BaseModel):
    dt: float = 0.02
    running: bool = True


class LogEntry(BaseModel):
    t: float
    pitch_deg: float
    roll_deg: float
    yaw_deg: float
    altitude: float
    airspeed: float
    autopilot: bool
