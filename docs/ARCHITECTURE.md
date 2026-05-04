# Architecture

## Vue d'ensemble

Le système est découpé en trois plans :

1. **Simulation** — modèle physique de l'avion (6DOF réduit, RK4).
2. **Contrôle** — boucles PID, contrôleur d'attitude, autopilot multi-modes.
3. **Interface** — API FastAPI (REST + WebSocket) et dashboard React.

```mermaid
flowchart LR
    subgraph Backend
      P[Physics<br/>AircraftDynamics] --> S[FlightSimulator]
      W[WindModel] --> S
      A[Autopilot<br/>cascade PID] --> S
      L[FlightLogger] --> S
      S --> API[FastAPI<br/>REST + WebSocket]
    end

    subgraph Frontend
      DASH[Dashboard React]
      DASH -->|REST| API
      API -->|WebSocket 20Hz| DASH
    end
```

## Boucles temps réel

- **Physique** : 50 Hz (`dt = 0.02 s`), intégration RK4.
- **Télémétrie WebSocket** : 20 Hz vers le frontend.
- **Logger** : ring buffer de 5000 échantillons (~100 s à 50 Hz).

## Cascade de contrôle

```mermaid
flowchart LR
    T_alt[Cible altitude] --> PID_alt
    T_hdg[Cible cap] --> PID_hdg
    T_spd[Cible vitesse] --> PID_spd

    PID_alt --> SP_pitch[Setpoint pitch]
    PID_hdg --> SP_roll[Setpoint roll]
    PID_spd --> THR[Throttle]

    SP_pitch --> PID_pitch --> EL[Elevator]
    SP_roll  --> PID_roll  --> AI[Aileron]
    SP_yaw[Setpoint yaw_rate=0] --> PID_yaw --> RD[Rudder]
```

L'autopilot est une cascade simple :
- boucles externes (lentes) calculent des consignes d'attitude,
- boucles internes (rapides) pilotent les actionneurs.

## Modules

| Chemin                                   | Rôle                                |
|------------------------------------------|-------------------------------------|
| `backend/app/simulation/aircraft_state`  | DTO de l'état avion                 |
| `backend/app/simulation/dynamics`        | Modèle dynamique + RK4              |
| `backend/app/simulation/disturbances`    | Vent stochastique (Dryden simplifié)|
| `backend/app/control/pid`                | PID anti-windup                     |
| `backend/app/control/attitude_controller`| Bundle pitch/roll/yaw               |
| `backend/app/control/autopilot`          | Cascade altitude/cap/vitesse        |
| `backend/app/core/simulator`             | Orchestrateur boucle async          |
| `backend/app/core/logger`                | Buffer + export JSON/CSV            |
| `backend/app/api/routes`                 | Endpoints REST + WebSocket          |
| `frontend/src/components/*`              | UI React (cockpit)                  |
| `frontend/src/hooks/useTelemetry`        | Abonnement WebSocket                |
