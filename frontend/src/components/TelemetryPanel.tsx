import type { AircraftStateDTO } from "../types/telemetry";

interface Props {
  state: AircraftStateDTO;
}

export default function TelemetryPanel({ state }: Props) {
  const items: Array<[string, string]> = [
    ["ALT", `${state.altitude.toFixed(0)} m`],
    ["IAS", `${state.airspeed.toFixed(1)} m/s`],
    ["VS", `${state.vertical_speed.toFixed(1)} m/s`],
    ["HDG", `${state.yaw_deg.toFixed(0)}°`],
    ["PITCH", `${state.pitch_deg.toFixed(1)}°`],
    ["ROLL", `${state.roll_deg.toFixed(1)}°`],
    ["THR", `${(state.throttle * 100).toFixed(0)} %`],
    ["T", `${state.t.toFixed(1)} s`],
  ];
  return (
    <div className="panel p-4">
      <div className="label mb-3">Telemetrie</div>
      <div className="grid grid-cols-4 gap-3">
        {items.map(([k, v]) => (
          <div key={k} className="flex flex-col">
            <span className="label">{k}</span>
            <span className="value text-cockpit-text text-lg">{v}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
