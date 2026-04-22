# Mini Flight Control System

Prototype de système de contrôle de vol simplifié.
Démonstrateur R&D : simulation 6DOF, contrôleurs PID, autopilot, dashboard temps réel.

## Stack

- **Backend** : Python 3.11, FastAPI, NumPy, WebSocket
- **Frontend** : React 18, TypeScript, Tailwind, Recharts
- **Simulation** : modèle dynamique avion simplifié, perturbations atmosphériques

## Démarrage rapide

```bash
# Backend
cd backend
python -m venv .venv && source .venv/Scripts/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

Accès : `http://localhost:5173`

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [API](docs/API.md)
- [Simulation](docs/SIMULATION.md)
- [Diagrammes](docs/diagrams/)
