#!/usr/bin/env bash
# Start Django and FastAPI backend services
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$SCRIPT_DIR/../backend"

echo "==> Backend directory: $BACKEND_DIR"

# ─── Django ───────────────────────────────────────────────────────────────────
echo ""
echo "==> Starting Django (port 8000)..."
cd "$BACKEND_DIR/django_app"
python manage.py migrate --run-syncdb
python manage.py runserver 0.0.0.0:8000 &
DJANGO_PID=$!
echo "    Django PID: $DJANGO_PID"

# ─── FastAPI ──────────────────────────────────────────────────────────────────
echo ""
echo "==> Starting FastAPI (port 8001)..."
cd "$BACKEND_DIR"
uvicorn fastapi_service.main:app --reload --host 0.0.0.0 --port 8001 &
FASTAPI_PID=$!
echo "    FastAPI PID: $FASTAPI_PID"

echo ""
echo "==> Services running:"
echo "    Django   → http://localhost:8000"
echo "    FastAPI  → http://localhost:8001"
echo "    FastAPI docs → http://localhost:8001/docs"
echo ""
echo "Press Ctrl+C to stop all services."

# Wait for both processes; exit if either dies
wait $DJANGO_PID $FASTAPI_PID
