import { useState } from "react";
import type { AutopilotDTO } from "../types/telemetry";
import { setAutopilot } from "../lib/api";

interface Props {
  autopilot: AutopilotDTO;
}

export default function AutopilotPanel({ autopilot }: Props) {
  const [altitude, setAlt] = useState(autopilot.altitude);
  const [heading, setHdg] = useState(autopilot.heading_deg);
  const [speed, setSpd] = useState(autopilot.airspeed);

  const apply = async (enable: boolean) => {
    await setAutopilot({
      enabled: enable,
      altitude,
      heading_deg: heading,
      airspeed: speed,
    });
  };

  return (
    <div className="panel p-4">
      <div className="flex items-center justify-between mb-3">
        <div className="label">Autopilot</div>
        <div className={`text-xs ${autopilot.enabled ? "text-cockpit-warn" : "text-cockpit-dim"}`}>
          {autopilot.enabled ? "ENGAGED" : "DISENGAGED"}
        </div>
      </div>
      <div className="grid grid-cols-3 gap-3 mb-3">
        <NumberField label="ALT (m)" value={altitude} onChange={setAlt} step={50} />
        <NumberField label="HDG (°)" value={heading} onChange={setHdg} step={5} />
        <NumberField label="IAS (m/s)" value={speed} onChange={setSpd} step={5} />
      </div>
      <div className="flex gap-2">
        <button
          onClick={() => apply(true)}
          className="flex-1 py-2 text-xs uppercase tracking-widest bg-cockpit-accent/15 border border-cockpit-accent text-cockpit-accent rounded hover:bg-cockpit-accent/30"
        >
          Engager
        </button>
        <button
          onClick={() => apply(false)}
          className="flex-1 py-2 text-xs uppercase tracking-widest border border-cockpit-line text-cockpit-text rounded hover:bg-cockpit-line"
        >
          Desengager
        </button>
      </div>
    </div>
  );
}

function NumberField({
  label,
  value,
  onChange,
  step,
}: {
  label: string;
  value: number;
  onChange: (v: number) => void;
  step: number;
}) {
  return (
    <label className="flex flex-col gap-1">
      <span className="label">{label}</span>
      <input
        type="number"
        value={Number.isFinite(value) ? value : 0}
        step={step}
        onChange={(e) => onChange(parseFloat(e.target.value || "0"))}
        className="bg-cockpit-bg border border-cockpit-line rounded px-2 py-1 text-cockpit-text text-sm"
      />
    </label>
  );
}
