# LTI Initial Project

Full-stack application scaffold with **Vue.js**, **Django**, **FastAPI**, and **PostgreSQL**.

---

## Tech Stack

| Layer      | Technology                  |
|------------|-----------------------------|
| Frontend   | Vue 3 + Vite + Axios        |
| Backend    | Django 5 + Django REST Framework |
| API        | FastAPI + Uvicorn            |
| Database   | PostgreSQL 16 (Docker)       |
| Container  | Docker + Docker Compose      |

---

## Project Structure

```
LTI-Initial-Project/
├── frontend/               # Vue 3 + Vite app
│   ├── src/
│   │   ├── components/     # ApiStatus component
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── backend/
│   ├── django_app/         # Django project
│   │   ├── lti_project/    # Project config (settings, urls)
│   │   ├── health/         # Health-check app
│   │   └── manage.py
│   ├── fastapi_service/    # FastAPI microservice
│   │   └── main.py
│   └── requirements.txt
│
├── database/
│   └── docker-compose.yml  # PostgreSQL container
│
├── scripts/
│   ├── start_frontend.sh
│   ├── start_backend.sh
│   └── start_all.sh
│
├── docker-compose.yml      # Root orchestrator
├── .env.example
└── .gitignore
```

---

## Quick Start

### 1. Clone & configure environment

```bash
git clone <repo-url>
cd LTI-Initial-Project

# Copy and review environment variables
cp .env.example backend/.env
```

### 2. Start PostgreSQL

```bash
docker compose -f database/docker-compose.yml up -d
# or using the root orchestrator:
docker compose up -d db
```

### 3. Start the Backend

**Django** (port 8000):

```bash
cd backend
pip install -r requirements.txt
cd django_app
python manage.py migrate
python manage.py runserver
```

**FastAPI** (port 8001):

```bash
cd backend
python -m uvicorn fastapi_service.main:app --reload --port 8001
```

### 4. Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173)

---

## API Endpoints

| Service  | Method | Endpoint     | Description          |
|----------|--------|--------------|----------------------|
| Django   | GET    | `/health/`   | Health check         |
| FastAPI  | GET    | `/api/ping`  | Ping/pong response   |
| FastAPI  | GET    | `/docs`      | Swagger UI           |
| FastAPI  | GET    | `/redoc`     | ReDoc documentation  |

### Example responses

**Django `/health/`**
```json
{
  "status": "ok",
  "service": "django",
  "database": "connected"
}
```

**FastAPI `/api/ping`**
```json
{
  "message": "pong",
  "service": "fastapi",
  "version": "0.1.0"
}
```

---

## Running with the root Docker Compose

```bash
# Start everything (db + django + fastapi + frontend)
docker compose up -d

# Stop everything
docker compose down
```

---

## Scripts

```bash
# Convenience scripts (requires services pre-installed)
bash scripts/start_frontend.sh
bash scripts/start_backend.sh
bash scripts/start_all.sh
```

---

## Running Tests

### FastAPI tests

Uses `pytest` + `TestClient`. No server needs to be running.

```bash
cd backend
pip install pytest        # only the first time
python -m pytest tests/test_fastapi.py -v
```

### Django tests

Uses Django's built-in test runner. Requires the PostgreSQL container running.

```bash
# Start DB if not already running
docker compose up -d db

cd backend/django_app
python manage.py test health
```

### Frontend tests

Uses [Vitest](https://vitest.dev/) + Vue Test Utils. Axios is mocked — no backend needed.

```bash
cd frontend
npm install               # installs vitest and @vue/test-utils
npm test                  # runs all tests once
npm run test:watch        # re-runs on file changes
```

---

## Development Notes

- Vite proxies `/health/` → Django (8000) and `/api/` → FastAPI (8001) in dev mode
- Django uses `django-cors-headers` to allow requests from the frontend origin
- FastAPI has CORS middleware configured for `localhost:5173`
- PostgreSQL credentials are loaded from `backend/.env` (copy from `.env.example`)
