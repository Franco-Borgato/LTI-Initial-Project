"""
Tests for the FastAPI microservice.

Run from the backend/ directory:
    pytest tests/test_fastapi.py -v
"""
from fastapi.testclient import TestClient
from fastapi_service.main import app, APP_VERSION

client = TestClient(app)


# ─── GET / ────────────────────────────────────────────────────────────────────

def test_root_returns_200():
    response = client.get("/")
    assert response.status_code == 200


def test_root_response_has_required_keys():
    data = client.get("/").json()
    assert "message" in data
    assert "docs" in data
    assert "version" in data


def test_root_message_mentions_service():
    data = client.get("/").json()
    assert "LTI FastAPI Service" in data["message"]


def test_root_docs_link():
    assert client.get("/").json()["docs"] == "/docs"


def test_root_version_matches_app_version():
    assert client.get("/").json()["version"] == APP_VERSION


# ─── GET /api/ping ────────────────────────────────────────────────────────────

def test_ping_returns_200():
    response = client.get("/api/ping")
    assert response.status_code == 200


def test_ping_response_has_required_keys():
    data = client.get("/api/ping").json()
    assert "message" in data
    assert "service" in data
    assert "version" in data


def test_ping_message_is_pong():
    assert client.get("/api/ping").json()["message"] == "pong"


def test_ping_service_is_fastapi():
    assert client.get("/api/ping").json()["service"] == "fastapi"


def test_ping_version_matches_app_version():
    assert client.get("/api/ping").json()["version"] == APP_VERSION


# ─── CORS ─────────────────────────────────────────────────────────────────────

def test_cors_allows_vite_dev_server():
    response = client.get(
        "/api/ping",
        headers={"Origin": "http://localhost:5173"},
    )
    assert response.headers.get("access-control-allow-origin") == "http://localhost:5173"


def test_cors_blocks_unknown_origin():
    response = client.get(
        "/api/ping",
        headers={"Origin": "http://evil.com"},
    )
    # FastAPI CORS middleware omits the header for disallowed origins
    assert response.headers.get("access-control-allow-origin") != "http://evil.com"


# ─── 404 ──────────────────────────────────────────────────────────────────────

def test_unknown_route_returns_404():
    assert client.get("/does-not-exist").status_code == 404
