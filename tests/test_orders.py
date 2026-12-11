from fastapi.testclient import TestClient

from app.main import app

def test_regular_order_returns_full_amount():
    with TestClient(app) as client:
        response = client.post("/orders", json={"amount_paise": 100000})

    assert response.status_code == 200
    assert response.json() == {"currency": "INR", "total_paise": 100000}

def test_discounted_order_return_reduced_amount():
    with TestClient(app) as client:
        response = client.post("/orders", json={"amount_paise": 100000, "discount_percent": 10})

    assert response.status_code == 200
    assert response.json() == {"currency": "INR", "total_paise": 90000}