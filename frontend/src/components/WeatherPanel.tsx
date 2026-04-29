import { useState } from "react";
import { setDisturbance } from "../lib/api";

interface Props {
  intensity: number;
}

export default function WeatherPanel({ intensity }: Props) {
  const [value, setValue] = useState(intensity);

  const apply = async (v: number) => {
    setValue(v);
    await setDisturbance(v);
  };

  const label =
    value < 0.05 ? "CALME" : value < 0.4 ? "LEGER" : value < 0.75 ? "MODERE" : "SEVERE";

  return (
    <div className="panel p-4">
      <div className="flex items-center justify-between mb-3">
        <div className="label">Perturbations meteo</div>
        <div
          className={`text-xs ${
            value > 0.6
              ? "text-cockpit-danger"
              : value > 0.2
              ? "text-cockpit-warn"
              : "text-cockpit-dim"
          }`}
        >
          {label}
        </div>
      </div>
      <input
        type="range"
        min={0}
        max={1}
        step={0.01}
        value={value}
        onChange={(e) => apply(parseFloat(e.target.value))}
        className="w-full accent-cockpit-accent"
      />
      <div className="flex justify-between text-[10px] text-cockpit-dim mt-1">
        <span>0%</span>
        <span>{(value * 100).toFixed(0)}%</span>
        <span>100%</span>
      </div>
    </div>
  );
}
