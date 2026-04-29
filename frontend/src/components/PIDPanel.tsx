import { useState } from "react";
import type { PIDAxis } from "../types/telemetry";
import { setPID } from "../lib/api";

const AXES: { id: PIDAxis; label: string; defaults: [number, number, number] }[] =
  [
    { id: "pitch", label: "PITCH", defaults: [1.4, 0.05, 0.6] },
    { id: "roll", label: "ROLL", defaults: [1.6, 0.02, 0.45] },
    { id: "yaw", label: "YAW", defaults: [0.8, 0.0, 0.25] },
    { id: "altitude", label: "ALT", defaults: [0.025, 0.002, 0.04] },
    { id: "heading", label: "HDG", defaults: [1.2, 0.0, 0.2] },
    { id: "speed", label: "SPD", defaults: [0.04, 0.01, 0.0] },
  ];

export default function PIDPanel() {
  const [axis, setAxis] = useState<PIDAxis>("pitch");
  const current = AXES.find((a) => a.id === axis)!;
  const [kp, setKp] = useState(current.defaults[0]);
  const [ki, setKi] = useState(current.defaults[1]);
  const [kd, setKd] = useState(current.defaults[2]);

  const select = (id: PIDAxis) => {
    const a = AXES.find((x) => x.id === id)!;
    setAxis(id);
    setKp(a.defaults[0]);
    setKi(a.defaults[1]);
    setKd(a.defaults[2]);
  };

  return (
    <div className="panel p-4">
      <div className="label mb-3">Reglage PID</div>
      <div className="flex flex-wrap gap-1 mb-3">
        {AXES.map((a) => (
          <button
            key={a.id}
            onClick={() => select(a.id)}
            className={`px-2 py-1 text-[10px] tracking-widest border rounded ${
              axis === a.id
                ? "border-cockpit-accent text-cockpit-accent"
                : "border-cockpit-line text-cockpit-dim hover:text-cockpit-text"
            }`}
          >
            {a.label}
          </button>
        ))}
      </div>
      <div className="grid grid-cols-3 gap-2 mb-3">
        <Slider label="Kp" value={kp} min={0} max={5} step={0.01} onChange={setKp} />
        <Slider label="Ki" value={ki} min={0} max={2} step={0.005} onChange={setKi} />
        <Slider label="Kd" value={kd} min={0} max={2} step={0.01} onChange={setKd} />
      </div>
      <button
        onClick={() => setPID(axis, kp, ki, kd)}
        className="w-full py-2 text-xs uppercase tracking-widest bg-cockpit-accent/15 border border-cockpit-accent text-cockpit-accent rounded hover:bg-cockpit-accent/30"
      >
        Appliquer
      </button>
    </div>
  );
}

function Slider({
  label,
  value,
  min,
  max,
  step,
  onChange,
}: {
  label: string;
  value: number;
  min: number;
  max: number;
  step: number;
  onChange: (v: number) => void;
}) {
  return (
    <div className="flex flex-col gap-1">
      <div className="flex justify-between">
        <span className="label">{label}</span>
        <span className="value text-xs text-cockpit-text">{value.toFixed(3)}</span>
      </div>
      <input
        type="range"
        min={min}
        max={max}
        step={step}
        value={value}
        onChange={(e) => onChange(parseFloat(e.target.value))}
        className="accent-cockpit-accent"
      />
    </div>
  );
}
