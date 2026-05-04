# API

Base URL : `http://127.0.0.1:8000/api`

## REST

| Méthode | Endpoint        | Description                          |
|---------|-----------------|--------------------------------------|
| GET     | `/state`        | État instantané de l'avion           |
| POST    | `/command`      | Commandes manuelles (-1..1)          |
| POST    | `/autopilot`    | Activation/cibles autopilot          |
| POST    | `/disturbance`  | Intensité perturbations (0..1)       |
| POST    | `/pid`          | Réglage gains PID d'un axe           |
| POST    | `/reset`        | Réinitialisation simulation          |
| GET     | `/logs?format=` | Export historique (`json` ou `csv`)  |

### Exemples

```bash
# Engager l'autopilot à 1500 m, cap 90, 80 m/s
curl -X POST http://127.0.0.1:8000/api/autopilot \
  -H "Content-Type: application/json" \
  -d '{"enabled": true, "altitude": 1500, "heading_deg": 90, "airspeed": 80}'

# Modifier les gains du PID roll
curl -X POST http://127.0.0.1:8000/api/pid \
  -H "Content-Type: application/json" \
  -d '{"axis": "roll", "kp": 2.0, "ki": 0.02, "kd": 0.25}'

# Activer une perturbation modérée
curl -X POST http://127.0.0.1:8000/api/disturbance \
  -H "Content-Type: application/json" \
  -d '{"intensity": 0.4}'
```

## WebSocket

`ws://127.0.0.1:8000/api/ws/telemetry` — diffusion à 20 Hz.

Format de trame :

```json
{
  "state": {
    "pitch_deg": 1.2, "roll_deg": -0.3, "yaw_deg": 87.4,
    "altitude": 1492.3, "airspeed": 79.8, "vertical_speed": 0.4,
    "throttle": 0.62, "t": 12.45
  },
  "autopilot": {
    "enabled": true, "altitude": 1500.0,
    "heading_deg": 90.0, "airspeed": 80.0
  },
  "wind_intensity": 0.4
}
```

## Schémas Pydantic

Voir `backend/app/models/schemas.py` ou la doc auto-générée FastAPI à
`http://127.0.0.1:8000/docs`.
