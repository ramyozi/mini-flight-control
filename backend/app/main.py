"""Point d'entree FastAPI."""
from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.simulator import FlightSimulator
from .api.routes import _attach


simulator = FlightSimulator()


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(simulator.run_loop())
    try:
        yield
    finally:
        simulator.running = False
        task.cancel()
        try:
            await task
        except (asyncio.CancelledError, Exception):
            pass


app = FastAPI(
    title="Mini Flight Control System",
    version="0.1.0",
    description="Prototype avionique : simulation 6DOF + PID + autopilot.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(_attach(simulator), prefix="/api")


@app.get("/")
async def root() -> dict:
    return {
        "name": "mini-flight-control",
        "status": "running",
        "endpoints": [
            "/api/state", "/api/command", "/api/autopilot",
            "/api/disturbance", "/api/pid", "/api/reset",
            "/api/logs", "/api/ws/telemetry",
        ],
    }
