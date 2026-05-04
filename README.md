# Mini Flight Control System

Prototype de système de contrôle de vol simplifié.
Démonstrateur R&D : simulation 6DOF, contrôleurs PID, autopilot multi-modes,
dashboard temps réel cockpit.

## Aperçu

| Sous-système | Stack |
|---|---|
| Backend | Python 3.11, FastAPI, NumPy, asyncio, WebSocket |
| Frontend | React 18, TypeScript, Tailwind, Recharts |
| Simulation | RK4, modèle aérodynamique linéarisé, Dryden simplifié |
| Contrôle | PID anti-windup, cascade altitude/cap/vitesse → attitude |

## Démarrage rapide

### Backend

```bash
cd backend
python -m venv .venv
# Windows : .venv\Scripts\Activate.ps1
source .venv/Scripts/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Dashboard : http://localhost:5173 — Swagger : http://127.0.0.1:8000/docs

### Tests

```bash
cd backend && pytest -v
```

## Fonctionnalités

- Horizon artificiel SVG (pitch / roll)
- Télémétrie temps réel (alt, IAS, VS, cap, throttle)
- Graphes dynamiques attitude / altitude / vitesse
- Autopilot engageable : maintien altitude, cap, vitesse
- Réglage en direct des gains PID des 6 boucles (pitch, roll, yaw, alt, hdg, spd)
- Perturbations atmosphériques modulables (calme → sévère)
- Commandes manuelles (gouvernes + manette)
- Export historique (JSON / CSV)
- Reset simulation à chaud

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [API REST + WebSocket](docs/API.md)
- [Modèle de simulation](docs/SIMULATION.md)
- [Guide de lancement](docs/GUIDE_LANCEMENT.md)
- [Diagrammes Mermaid](docs/diagrams/)

## Structure

```
mini-flight-control/
├── backend/
│   ├── app/
│   │   ├── api/          routes REST + WebSocket
│   │   ├── core/         simulator + logger
│   │   ├── control/      PID, attitude, autopilot
│   │   ├── models/       schemas Pydantic
│   │   └── simulation/   dynamics, state, disturbances
│   └── tests/            tests pytest
├── frontend/
│   └── src/
│       ├── components/   horizon, panneaux cockpit, graphes
│       ├── hooks/        WebSocket telemetry
│       └── lib/          client API
├── docs/                 documentation + diagrammes
└── scripts/              lancement dev
```

## Limites

Modèle volontairement pédagogique : pas de qualification certif, pas de
couplages aérodynamiques fins, pas d'effet de sol. Pour un usage réaliste,
remplacer `AircraftDynamics` par JSBSim ou équivalent.
