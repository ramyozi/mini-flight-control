#!/usr/bin/env bash
# Lancement environnement de developpement (Linux / macOS)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "[1/2] Backend FastAPI..."
( cd "$ROOT/backend" && uvicorn app.main:app --reload --port 8000 ) &
BACK_PID=$!

cleanup() { kill $BACK_PID 2>/dev/null || true; }
trap cleanup EXIT

sleep 2

echo "[2/2] Frontend Vite..."
( cd "$ROOT/frontend" && npm run dev )
