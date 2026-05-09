# backend/tests/test_booking.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.mark.asyncio
async def test_create_booking():
    # First create user and product
    user_resp = client.post("/users/", json={"email": "user@example.com", "password": "pw"})
    user_id = user_resp.json()["id"]
    prod_resp = client.post("/products/", json={"name": "Trip", "description": "Desc", "price": 100.0, "details": {}})
    prod_id = prod_resp.json()["id"]
    payload = {
        "user_id": user_id,
        "product_id": prod_id,
        "start_date": "2024-10-01T00:00:00",
        "end_date": "2024-10-05T00:00:00",
        "total_price": 500.0
    }
    resp = client.post("/bookings/", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["user_id"] == user_id
    assert data["product_id"] == prod_id
    assert data["status"] == "confirmed"
