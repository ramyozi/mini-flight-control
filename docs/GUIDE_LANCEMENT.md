# Guide de lancement

## Pré-requis

- Python 3.11+
- Node.js 18+

## Backend

```bash
cd backend
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

API disponible sur :
- http://127.0.0.1:8000 (racine)
- http://127.0.0.1:8000/docs (Swagger)
- ws://127.0.0.1:8000/api/ws/telemetry (télémétrie)

## Frontend

```bash
cd frontend
npm install
npm run dev
```

Dashboard sur http://localhost:5173 (proxy `/api` vers le backend).

## Tests backend

```bash
cd backend
pytest -v
```

## Scripts utilitaires

- `scripts/start_dev.ps1` (Windows) — lance backend + frontend
- `scripts/start_dev.sh` (Linux/macOS) — équivalent
