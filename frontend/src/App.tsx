import Header from "./components/Header";
import ArtificialHorizon from "./components/ArtificialHorizon";
import TelemetryPanel from "./components/TelemetryPanel";
import AutopilotPanel from "./components/AutopilotPanel";
import PIDPanel from "./components/PIDPanel";
import WeatherPanel from "./components/WeatherPanel";
import LiveCharts from "./components/LiveCharts";
import LogsPanel from "./components/LogsPanel";
import ManualControls from "./components/ManualControls";
import { useTelemetry } from "./hooks/useTelemetry";

export default function App() {
  const { frame, connected, history } = useTelemetry();

  return (
    <div className="min-h-screen flex flex-col">
      <Header
        connected={connected}
        autopilotOn={frame?.autopilot.enabled ?? false}
      />
      <main className="flex-1 p-4 grid grid-cols-12 gap-4">
        {/* Colonne gauche : horizon + autopilot + PID */}
        <section className="col-span-12 lg:col-span-4 flex flex-col gap-4">
          <div className="panel p-4 flex justify-center">
            {frame ? (
              <ArtificialHorizon
                pitchDeg={frame.state.pitch_deg}
                rollDeg={frame.state.roll_deg}
              />
            ) : (
              <div className="text-cockpit-dim text-sm py-12">
                En attente de telemetrie...
              </div>
            )}
          </div>
          {frame && <AutopilotPanel autopilot={frame.autopilot} />}
          <PIDPanel />
        </section>

        {/* Colonne centrale : telemetrie + graphes */}
        <section className="col-span-12 lg:col-span-5 flex flex-col gap-4">
          {frame && <TelemetryPanel state={frame.state} />}
          <LiveCharts history={history} />
        </section>

        {/* Colonne droite : meteo + commandes + logs */}
        <section className="col-span-12 lg:col-span-3 flex flex-col gap-4">
          {frame && <WeatherPanel intensity={frame.wind_intensity} />}
          <ManualControls />
          <LogsPanel />
        </section>
      </main>
      <footer className="border-t border-cockpit-line px-6 py-2 text-[10px] text-cockpit-dim flex justify-between">
        <span>Mini Flight Control · prototype R&D</span>
        <span>WS /api/ws/telemetry · 20 Hz</span>
      </footer>
    </div>
  );
}
