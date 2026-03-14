# Frontend — Vue 3 + Vite

## Setup

```bash
npm install
```

## Run (development)

```bash
npm run dev
# → http://localhost:5173
```

## Build (production)

```bash
npm run build
# output in dist/
```

## Proxy

Vite proxies API calls in development mode:

| Path prefix | Target              |
|-------------|---------------------|
| `/health/`  | `localhost:8000` (Django)  |
| `/api/`     | `localhost:8001` (FastAPI) |

Configure proxy targets in `vite.config.js`.
