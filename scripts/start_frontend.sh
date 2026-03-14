#!/usr/bin/env bash
# Start the Vue.js frontend (development mode)
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FRONTEND_DIR="$SCRIPT_DIR/../frontend"

echo "==> Starting Frontend (Vue 3 + Vite)"
echo "    Directory : $FRONTEND_DIR"
echo "    URL       : http://localhost:5173"
echo ""

cd "$FRONTEND_DIR"

if [ ! -d "node_modules" ]; then
  echo "==> node_modules not found. Running npm install..."
  npm install
fi

npm run dev
