import { useEffect, useRef, useState } from "react";
import type { TelemetryFrame } from "../types/telemetry";

export interface TelemetrySample {
  t: number;
  pitch: number;
  roll: number;
  yaw: number;
  altitude: number;
  airspeed: number;
}

const HISTORY_SIZE = 300;

export function useTelemetry() {
  const [frame, setFrame] = useState<TelemetryFrame | null>(null);
  const [connected, setConnected] = useState(false);
  const [history, setHistory] = useState<TelemetrySample[]>([]);
  const wsRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    let cancelled = false;
    let retryTimer: number | null = null;

    const connect = () => {
      const proto = window.location.protocol === "https:" ? "wss" : "ws";
      const url = `${proto}://${window.location.host}/api/ws/telemetry`;
      const ws = new WebSocket(url);
      wsRef.current = ws;

      ws.onopen = () => setConnected(true);
      ws.onclose = () => {
        setConnected(false);
        if (!cancelled) {
          retryTimer = window.setTimeout(connect, 1000);
        }
      };
      ws.onerror = () => ws.close();
      ws.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data) as TelemetryFrame;
          setFrame(data);
          setHistory((prev) => {
            const next: TelemetrySample = {
              t: data.state.t,
              pitch: data.state.pitch_deg,
              roll: data.state.roll_deg,
              yaw: data.state.yaw_deg,
              altitude: data.state.altitude,
              airspeed: data.state.airspeed,
            };
            const arr = [...prev, next];
            if (arr.length > HISTORY_SIZE) arr.shift();
            return arr;
          });
        } catch {
          // ignore malformed frames
        }
      };
    };

    connect();
    return () => {
      cancelled = true;
      if (retryTimer) window.clearTimeout(retryTimer);
      wsRef.current?.close();
    };
  }, []);

  return { frame, connected, history };
}
