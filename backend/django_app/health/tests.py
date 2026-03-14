"""
Tests for the Django health-check endpoint.

Run from the backend/django_app/ directory:
    python manage.py test health
"""
from unittest.mock import patch
from django.db import OperationalError
from django.test import TestCase, Client


class HealthCheckTests(TestCase):

    def setUp(self):
        self.client = Client()

    # ─── Status code ──────────────────────────────────────────────────────────

    def test_returns_200(self):
        response = self.client.get("/health/")
        self.assertEqual(response.status_code, 200)

    def test_returns_json(self):
        response = self.client.get("/health/")
        self.assertEqual(response["Content-Type"], "application/json")

    # ─── Response shape ───────────────────────────────────────────────────────

    def test_response_has_required_keys(self):
        data = self.client.get("/health/").json()
        for key in ("status", "service", "database", "version"):
            self.assertIn(key, data)

    def test_status_is_ok(self):
        self.assertEqual(self.client.get("/health/").json()["status"], "ok")

    def test_service_is_django(self):
        self.assertEqual(self.client.get("/health/").json()["service"], "django")

    def test_version_is_present(self):
        data = self.client.get("/health/").json()
        self.assertIsInstance(data["version"], str)
        self.assertTrue(len(data["version"]) > 0)

    # ─── Database connectivity ────────────────────────────────────────────────

    def test_database_connected_when_db_is_up(self):
        self.assertEqual(self.client.get("/health/").json()["database"], "connected")

    def test_database_unavailable_when_db_is_down(self):
        with patch(
            "health.views.connection.ensure_connection",
            side_effect=OperationalError("connection refused"),
        ):
            response = self.client.get("/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["database"], "unavailable")

    def test_status_still_ok_when_db_is_down(self):
        """The endpoint itself is healthy even if the DB is down."""
        with patch(
            "health.views.connection.ensure_connection",
            side_effect=OperationalError("connection refused"),
        ):
            response = self.client.get("/health/")
        self.assertEqual(response.json()["status"], "ok")

    # ─── HTTP methods ─────────────────────────────────────────────────────────

    def test_post_not_allowed(self):
        self.assertEqual(self.client.post("/health/").status_code, 405)

    def test_put_not_allowed(self):
        self.assertEqual(self.client.put("/health/").status_code, 405)

    def test_delete_not_allowed(self):
        self.assertEqual(self.client.delete("/health/").status_code, 405)
