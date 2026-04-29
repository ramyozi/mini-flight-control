import type { PIDAxis } from "../types/telemetry";

const BASE = "/api";

async function jsonPost(path: string, body: unknown): Promise<unknown> {
  const res = await fetch(`${BASE}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(`POST ${path} -> ${res.status}`);
  return res.json();
}

export async function sendCommand(cmd: {
  elevator?: number;
  aileron?: number;
  rudder?: number;
  throttle?: number;
}): Promise<void> {
  await jsonPost("/command", {
    elevator: cmd.elevator ?? 0,
    aileron: cmd.aileron ?? 0,
    rudder: cmd.rudder ?? 0,
    throttle: cmd.throttle ?? 0.5,
  });
}

export async function setAutopilot(cfg: {
  enabled: boolean;
  altitude?: number;
  heading_deg?: number;
  airspeed?: number;
}): Promise<void> {
  await jsonPost("/autopilot", cfg);
}

export async function setDisturbance(intensity: number): Promise<void> {
  await jsonPost("/disturbance", { intensity });
}

export async function setPID(axis: PIDAxis, kp: number, ki: number, kd: number): Promise<void> {
  await jsonPost("/pid", { axis, kp, ki, kd });
}

export async function resetSim(): Promise<void> {
  await jsonPost("/reset", {});
}

export function downloadLogs(format: "json" | "csv"): void {
  window.open(`${BASE}/logs?format=${format}`, "_blank");
}
