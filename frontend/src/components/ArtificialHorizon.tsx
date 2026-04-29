interface Props {
  pitchDeg: number;
  rollDeg: number;
  size?: number;
}

/**
 * Horizon artificiel SVG. Sky / ground se decalent verticalement
 * en fonction du pitch ; le tout pivote selon le roll.
 */
export default function ArtificialHorizon({
  pitchDeg,
  rollDeg,
  size = 280,
}: Props) {
  const r = size / 2;
  const pixelsPerDeg = size / 90; // 90 deg visible
  const pitchOffset = -pitchDeg * pixelsPerDeg;

  const ladder: number[] = [];
  for (let p = -60; p <= 60; p += 10) ladder.push(p);

  return (
    <div className="flex flex-col items-center gap-2">
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
        <defs>
          <clipPath id="horizon-circle">
            <circle cx={r} cy={r} r={r - 4} />
          </clipPath>
        </defs>
        <g clipPath="url(#horizon-circle)">
          <g transform={`rotate(${-rollDeg} ${r} ${r})`}>
            <g transform={`translate(0 ${pitchOffset})`}>
              {/* Ciel */}
              <rect x={-size} y={-size} width={size * 3} height={size * 2} fill="#1d4ed8" />
              {/* Sol */}
              <rect x={-size} y={r} width={size * 3} height={size * 2} fill="#7c2d12" />
              {/* Ligne d'horizon */}
              <line
                x1={-size}
                y1={r}
                x2={size * 2}
                y2={r}
                stroke="#fef3c7"
                strokeWidth={2}
              />
              {/* Echelle d'assiette */}
              {ladder.map((p) => {
                const y = r - p * pixelsPerDeg;
                const w = p % 30 === 0 ? 80 : 40;
                return (
                  <g key={p}>
                    <line
                      x1={r - w / 2}
                      y1={y}
                      x2={r + w / 2}
                      y2={y}
                      stroke="#fef3c7"
                      strokeWidth={1}
                    />
                    {p !== 0 && (
                      <text
                        x={r + w / 2 + 6}
                        y={y + 4}
                        fill="#fef3c7"
                        fontSize={10}
                        fontFamily="monospace"
                      >
                        {p}
                      </text>
                    )}
                  </g>
                );
              })}
            </g>
          </g>
        </g>
        {/* Cadre exterieur */}
        <circle cx={r} cy={r} r={r - 4} fill="none" stroke="#1c2430" strokeWidth={3} />
        {/* Index avion fixe */}
        <g stroke="#facc15" strokeWidth={3} fill="none">
          <line x1={r - 60} y1={r} x2={r - 20} y2={r} />
          <line x1={r + 20} y1={r} x2={r + 60} y2={r} />
          <circle cx={r} cy={r} r={3} fill="#facc15" />
        </g>
        {/* Index roulis */}
        <g stroke="#e2e8f0" strokeWidth={1.5} fill="none">
          {[-60, -30, 0, 30, 60].map((a) => {
            const rad = (a * Math.PI) / 180;
            const x1 = r + (r - 8) * Math.sin(rad);
            const y1 = r - (r - 8) * Math.cos(rad);
            const x2 = r + (r - 18) * Math.sin(rad);
            const y2 = r - (r - 18) * Math.cos(rad);
            return <line key={a} x1={x1} y1={y1} x2={x2} y2={y2} />;
          })}
        </g>
        {/* Pointeur de roulis */}
        <g transform={`rotate(${-rollDeg} ${r} ${r})`}>
          <polygon
            points={`${r - 6},20 ${r + 6},20 ${r},32`}
            fill="#facc15"
          />
        </g>
      </svg>
      <div className="flex gap-6 text-xs text-cockpit-dim">
        <div>
          <span className="label mr-1">PITCH</span>
          <span className="value text-cockpit-text">{pitchDeg.toFixed(1)}°</span>
        </div>
        <div>
          <span className="label mr-1">ROLL</span>
          <span className="value text-cockpit-text">{rollDeg.toFixed(1)}°</span>
        </div>
      </div>
    </div>
  );
}
