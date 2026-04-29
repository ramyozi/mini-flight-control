export interface AircraftStateDTO {
  pitch: number;
  roll: number;
  yaw: number;
  pitch_rate: number;
  roll_rate: number;
  yaw_rate: number;
  airspeed: number;
  altitude: number;
  vertical_speed: number;
  x: number;
  y: number;
  elevator: number;
  aileron: number;
  rudder: number;
  throttle: number;
  t: number;
  pitch_deg: number;
  roll_deg: number;
  yaw_deg: number;
}

export interface AutopilotDTO {
  enabled: boolean;
  altitude: number;
  heading_deg: number;
  airspeed: number;
}

export interface TelemetryFrame {
  state: AircraftStateDTO;
  autopilot: AutopilotDTO;
  wind_intensity: number;
}

export type PIDAxis =
  | "pitch"
  | "roll"
  | "yaw"
  | "altitude"
  | "heading"
  | "speed";
