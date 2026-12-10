"""Tests for Fiscoryn's initial API endpoints."""

import pytest
from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_valid_sample():
    payload = {
        "description": "Office rent",
        "amount": "15000.00",
    }

    response = client.post("/api/v1/sample", json=payload)

    assert response.status_code == 200
    assert response.json() == payload


@pytest.mark.parametrize(
    "payload",
    [
        {"amount": "15000.00"},
        {"description": "Office rent"},
        {"description": "Office rent", "amount": "hello"},
        {"description": "", "amount": "15000.00"},
        {"description": "   ", "amount": "15000.00"},
        {"description": "a" * 256, "amount": "15000.00"},
        {"description": "Office rent", "amount": "-500"},
        {"description": "Office rent", "amount": "0"},
        {"description": "Office rent", "amount": "150.123"},
        {"description": "Office rent", "amount": "1000000000000"},
        {
            "description": "Office rent",
            "amount": "15000.00",
            "extra_field": "unexpected",
        },
        {},
    ],
)
def test_invalid_sample(payload):
    response = client.post("/api/v1/sample", json=payload)

    assert response.status_code == 422


def test_empty_request_body():
    response = client.post("/api/v1/sample")

    assert response.status_code == 422


def test_unknown_route():
    response = client.get("/unknown")

    assert response.status_code == 404


def test_openapi_schema():
    response = client.get("/openapi.json")

    assert response.status_code == 200

    paths = response.json()["paths"]

    assert "/health" in paths
    assert "/api/v1/sample" in paths
