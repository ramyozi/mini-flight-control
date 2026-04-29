interface Props {
  connected: boolean;
  autopilotOn: boolean;
}

export default function Header({ connected, autopilotOn }: Props) {
  return (
    <header className="flex items-center justify-between px-6 py-3 border-b border-cockpit-line bg-cockpit-panel">
      <div className="flex items-center gap-3">
        <div className="w-2 h-6 bg-cockpit-accent" />
        <div>
          <div className="text-cockpit-text text-sm tracking-widest">
            MINI FLIGHT CONTROL SYSTEM
          </div>
          <div className="text-[10px] text-cockpit-dim uppercase">
            R&D Demonstrator · v0.1.0
          </div>
        </div>
      </div>
      <div className="flex items-center gap-4 text-xs">
        <Badge label="LINK" ok={connected} />
        <Badge label="AP" ok={autopilotOn} highlight />
      </div>
    </header>
  );
}

function Badge({
  label,
  ok,
  highlight = false,
}: {
  label: string;
  ok: boolean;
  highlight?: boolean;
}) {
  const color = ok
    ? highlight
      ? "text-cockpit-warn border-cockpit-warn"
      : "text-cockpit-accent border-cockpit-accent"
    : "text-cockpit-dim border-cockpit-line";
  return (
    <div className={`px-2 py-1 border rounded ${color}`}>
      <span className="opacity-70 mr-1">{label}</span>
      <span>{ok ? "ON" : "OFF"}</span>
    </div>
  );
}
