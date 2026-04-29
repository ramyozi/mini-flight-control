import { downloadLogs, resetSim } from "../lib/api";

export default function LogsPanel() {
  return (
    <div className="panel p-4">
      <div className="label mb-3">Historique simulation</div>
      <div className="flex flex-wrap gap-2">
        <button
          onClick={() => downloadLogs("json")}
          className="px-3 py-2 text-xs uppercase tracking-widest border border-cockpit-line text-cockpit-text rounded hover:bg-cockpit-line"
        >
          Export JSON
        </button>
        <button
          onClick={() => downloadLogs("csv")}
          className="px-3 py-2 text-xs uppercase tracking-widest border border-cockpit-line text-cockpit-text rounded hover:bg-cockpit-line"
        >
          Export CSV
        </button>
        <button
          onClick={() => resetSim()}
          className="px-3 py-2 text-xs uppercase tracking-widest border border-cockpit-danger text-cockpit-danger rounded hover:bg-cockpit-danger/10"
        >
          Reset simulation
        </button>
      </div>
    </div>
  );
}
