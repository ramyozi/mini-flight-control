"""Routes REST + WebSocket exposees au dashboard."""
from __future__ import annotations

import asyncio
import json
import math
from typing import Any

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.responses import PlainTextResponse, JSONResponse

from ..core.simulator import FlightSimulator
from ..models.schemas import (
    ControlCommand,
    PIDGains,
    AutopilotConfig,
    DisturbanceConfig,
)


router = APIRouter()


def _attach(simulator: FlightSimulator) -> APIRouter:
    """Retourne un router lie a une instance de simulateur."""

    @router.get("/state")
    async def get_state() -> dict:
        return simulator.state.to_dict()

    @router.post("/command")
    async def post_command(cmd: ControlCommand) -> dict:
        await simulator.set_command(
            elevator=cmd.elevator,
            aileron=cmd.aileron,
            rudder=cmd.rudder,
            throttle=cmd.throttle,
        )
        return {"ok": True, "command": cmd.model_dump()}

    @router.post("/autopilot")
    async def post_autopilot(cfg: AutopilotConfig) -> dict:
        await simulator.set_autopilot(
            enabled=cfg.enabled,
            altitude=cfg.altitude,
            heading_deg=cfg.heading_deg,
            airspeed=cfg.airspeed,
        )
        return {
            "ok": True,
            "enabled": simulator.autopilot.enabled,
            "targets": {
                "altitude": simulator.autopilot.targets.altitude,
                "heading_deg": math.degrees(
                    simulator.autopilot.targets.heading),
                "airspeed": simulator.autopilot.targets.airspeed,
            },
        }

    @router.post("/disturbance")
    async def post_disturbance(cfg: DisturbanceConfig) -> dict:
        await simulator.set_disturbance(cfg.intensity)
        return {"ok": True, "intensity": simulator.wind.intensity}

    @router.post("/pid")
    async def post_pid(gains: PIDGains) -> dict:
        ap = simulator.autopilot
        att = ap.attitude
        mapping = {
            "pitch": att.pitch,
            "roll": att.roll,
            "yaw": att.yaw,
            "altitude": ap.altitude_pid,
            "heading": ap.heading_pid,
            "speed": ap.speed_pid,
        }
        ctrl = mapping[gains.axis]
        ctrl.set_gains(gains.kp, gains.ki, gains.kd)
        return {
            "ok": True,
            "axis": gains.axis,
            "kp": ctrl.kp, "ki": ctrl.ki, "kd": ctrl.kd,
        }

    @router.post("/reset")
    async def post_reset() -> dict:
        await simulator.reset()
        return {"ok": True}

    @router.get("/logs")
    async def get_logs(format: str = "json") -> Any:
        if format == "csv":
            return PlainTextResponse(
                simulator.logger.to_csv(),
                media_type="text/csv",
                headers={
                    "Content-Disposition":
                        "attachment; filename=flight_log.csv"
                },
            )
        return JSONResponse(simulator.logger.entries())

    @router.websocket("/ws/telemetry")
    async def telemetry_ws(ws: WebSocket) -> None:
        await ws.accept()
        try:
            while True:
                payload = {
                    "state": simulator.state.to_dict(),
                    "autopilot": {
                        "enabled": simulator.autopilot.enabled,
                        "altitude": simulator.autopilot.targets.altitude,
                        "heading_deg": math.degrees(
                            simulator.autopilot.targets.heading),
                        "airspeed": simulator.autopilot.targets.airspeed,
                    },
                    "wind_intensity": simulator.wind.intensity,
                }
                await ws.send_text(json.dumps(payload))
                await asyncio.sleep(0.05)  # 20 Hz vers le frontend
        except WebSocketDisconnect:
            return

    return router
