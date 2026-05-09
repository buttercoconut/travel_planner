# backend/tests/test_travel_product.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.mark.asyncio
async def test_create_product():
    payload = {
        "name": "Paris Getaway",
        "description": "A romantic trip to Paris.",
        "price": 1200.0,
        "details": {"duration": "5 days", "hotel": "Hotel Le Meurice"}
    }
    response = client.post("/products/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == payload["name"]
    assert "id" in data
