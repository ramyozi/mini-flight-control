import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import type { TelemetrySample } from "../hooks/useTelemetry";

interface Props {
  history: TelemetrySample[];
}

export default function LiveCharts({ history }: Props) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
      <Chart
        title="Attitude (deg)"
        data={history}
        series={[
          { key: "pitch", color: "#22d3ee" },
          { key: "roll", color: "#facc15" },
        ]}
      />
      <Chart
        title="Altitude (m) / Vitesse (m/s)"
        data={history}
        series={[
          { key: "altitude", color: "#22d3ee" },
          { key: "airspeed", color: "#a3e635" },
        ]}
      />
    </div>
  );
}

function Chart({
  title,
  data,
  series,
}: {
  title: string;
  data: TelemetrySample[];
  series: { key: keyof TelemetrySample; color: string }[];
}) {
  return (
    <div className="panel p-4 h-64">
      <div className="label mb-2">{title}</div>
      <ResponsiveContainer width="100%" height="90%">
        <LineChart data={data}>
          <CartesianGrid stroke="#1c2430" strokeDasharray="3 3" />
          <XAxis
            dataKey="t"
            stroke="#64748b"
            tickFormatter={(v) => v.toFixed(0)}
            tick={{ fontSize: 10 }}
          />
          <YAxis stroke="#64748b" tick={{ fontSize: 10 }} />
          <Tooltip
            contentStyle={{
              background: "#0f141b",
              border: "1px solid #1c2430",
              fontSize: 11,
            }}
          />
          {series.map((s) => (
            <Line
              key={String(s.key)}
              type="monotone"
              dataKey={s.key as string}
              stroke={s.color}
              strokeWidth={1.5}
              dot={false}
              isAnimationActive={false}
            />
          ))}
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
