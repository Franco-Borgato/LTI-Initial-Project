#!/usr/bin/env bash
# Start the full stack: PostgreSQL (Docker), Django, FastAPI, and Vue frontend
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$SCRIPT_DIR/.."

echo "╔══════════════════════════════════════════════════╗"
echo "║          LTI Project — Full Stack Start          ║"
echo "╚══════════════════════════════════════════════════╝"
echo ""

# ─── 1. PostgreSQL ────────────────────────────────────────────────────────────
echo "==> [1/3] Starting PostgreSQL with Docker..."
cd "$ROOT_DIR"
docker compose -f database/docker-compose.yml up -d
echo "    Waiting for PostgreSQL to be ready..."
sleep 3

# ─── 2. Backend ───────────────────────────────────────────────────────────────
echo ""
echo "==> [2/3] Starting backend services..."
bash "$SCRIPT_DIR/start_backend.sh" &
BACKEND_PID=$!

sleep 2

# ─── 3. Frontend ──────────────────────────────────────────────────────────────
echo ""
echo "==> [3/3] Starting frontend..."
bash "$SCRIPT_DIR/start_frontend.sh" &
FRONTEND_PID=$!

echo ""
echo "═══════════════════════════════════════════════════"
echo "  All services started:"
echo "  Frontend  → http://localhost:5173"
echo "  Django    → http://localhost:8000"
echo "  FastAPI   → http://localhost:8001"
echo "  API Docs  → http://localhost:8001/docs"
echo "═══════════════════════════════════════════════════"
echo ""
echo "Press Ctrl+C to stop."

wait $BACKEND_PID $FRONTEND_PID
