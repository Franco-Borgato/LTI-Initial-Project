"""
FastAPI microservice — LTI Project
Run from backend/ directory:
    uvicorn fastapi_service.main:app --reload --port 8001
"""
import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Load .env from backend/ (current working directory when running uvicorn)
load_dotenv(Path(__file__).resolve().parent.parent / '.env')

APP_VERSION = "0.1.0"

app = FastAPI(
    title="LTI FastAPI Service",
    description="Lightweight async API endpoints for the LTI project",
    version=APP_VERSION,
)

# ─── CORS ─────────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # Vite dev server
        "http://127.0.0.1:5173",
        "http://localhost:8000",   # Django (server-to-server)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─── Routes ───────────────────────────────────────────────────────────────────

@app.get("/")
async def root():
    return {
        "message": "LTI FastAPI Service is running",
        "docs": "/docs",
        "version": APP_VERSION,
    }


@app.get("/api/ping")
async def ping():
    """Health / ping endpoint."""
    return {
        "message": "pong",
        "service": "fastapi",
        "version": APP_VERSION,
    }
