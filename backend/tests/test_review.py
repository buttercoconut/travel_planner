# backend/tests/test_review.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.mark.asyncio
async def test_create_review():
    # Create user and product
    user_resp = client.post("/users/", json={"email": "rev@example.com", "password": "pw"})
    user_id = user_resp.json()["id"]
    prod_resp = client.post("/products/", json={"name": "Trip", "description": "Desc", "price": 100.0, "details": {}})
    prod_id = prod_resp.json()["id"]
    payload = {
        "user_id": user_id,
        "product_id": prod_id,
        "rating": 5,
        "comment": "Great trip!"
    }
    resp = client.post("/reviews/", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["rating"] == 5
    assert data["comment"] == "Great trip!"
