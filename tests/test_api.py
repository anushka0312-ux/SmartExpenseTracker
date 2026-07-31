from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Pizza",
            "amount": 350,
            "category": "Food",
            "date": "2026-07-31"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Pizza"


def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200


def test_get_expense():
    response = client.get("/expenses/1")
    assert response.status_code in [200, 404]


def test_delete_expense():
    response = client.delete("/expenses/1")
    assert response.status_code in [200, 404]