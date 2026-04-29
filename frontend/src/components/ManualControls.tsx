import { useState } from "react";
import { sendCommand } from "../lib/api";

export default function ManualControls() {
  const [elevator, setEl] = useState(0);
  const [aileron, setAi] = useState(0);
  const [rudder, setRu] = useState(0);
  const [throttle, setTh] = useState(0.5);

  const push = (e = elevator, a = aileron, r = rudder, t = throttle) => {
    setEl(e); setAi(a); setRu(r); setTh(t);
    sendCommand({ elevator: e, aileron: a, rudder: r, throttle: t });
  };

  return (
    <div className="panel p-4">
      <div className="label mb-3">Commandes manuelles</div>
      <div className="grid grid-cols-2 gap-3 text-xs">
        <Slider label="Elevator" value={elevator} min={-1} max={1} step={0.05}
                onChange={(v) => push(v, aileron, rudder, throttle)} />
        <Slider label="Aileron" value={aileron} min={-1} max={1} step={0.05}
                onChange={(v) => push(elevator, v, rudder, throttle)} />
        <Slider label="Rudder" value={rudder} min={-1} max={1} step={0.05}
                onChange={(v) => push(elevator, aileron, v, throttle)} />
        <Slider label="Throttle" value={throttle} min={0} max={1} step={0.02}
                onChange={(v) => push(elevator, aileron, rudder, v)} />
      </div>
      <div className="text-[10px] text-cockpit-dim mt-2">
        Note : l'autopilot ecrase ces commandes lorsqu'il est engage.
      </div>
    </div>
  );
}

function Slider(props: {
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
        <span className="label">{props.label}</span>
        <span className="value text-cockpit-text">{props.value.toFixed(2)}</span>
      </div>
      <input
        type="range"
        min={props.min}
        max={props.max}
        step={props.step}
        value={props.value}
        onChange={(e) => props.onChange(parseFloat(e.target.value))}
        className="accent-cockpit-accent"
      />
    </div>
  );
}
