# Backend

Contains two services:

- **Django** — main web framework, ORM, and `/health/` endpoint (port 8000)
- **FastAPI** — lightweight async API with `/api/ping` endpoint (port 8001)

---

## Setup

```bash
cd backend

# (recommended) create a virtual environment
python -m venv venv
source venv/bin/activate       # Linux/macOS
# venv\Scripts\activate        # Windows

pip install -r requirements.txt

# Copy environment file
cp .env.example .env
```

---

## Run Django

```bash
cd backend/django_app
python manage.py migrate
python manage.py runserver
# → http://localhost:8000
# → http://localhost:8000/health/
```

## Run FastAPI

```bash
cd backend
uvicorn fastapi_service.main:app --reload --port 8001
# → http://localhost:8001
# → http://localhost:8001/api/ping
# → http://localhost:8001/docs  (Swagger UI)
```

---

## Project layout

```
backend/
├── django_app/
│   ├── manage.py
│   ├── lti_project/        # Django project config
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   └── health/             # Health-check app
│       ├── views.py
│       └── urls.py
├── fastapi_service/
│   └── main.py
├── requirements.txt
└── .env
```
