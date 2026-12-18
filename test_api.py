import os
import tempfile

# Use an isolated SQLite database for tests.
db_file = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
os.environ["DATABASE_URL"] = f"sqlite:///{db_file.name}"

from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_list_product():
    payload = {
        "sku": "SKU-TEST-001",
        "name": "Demo Keyboard",
        "quantity": 12,
        "reorder_level": 3,
    }
    created = client.post("/api/v1/products", json=payload)
    assert created.status_code == 201
    assert created.json()["sku"] == payload["sku"]

    listed = client.get("/api/v1/products")
    assert listed.status_code == 200
    assert any(item["sku"] == payload["sku"] for item in listed.json())


def test_duplicate_sku_returns_conflict():
    payload = {"sku": "SKU-DUP-1", "name": "First Product"}
    assert client.post("/api/v1/products", json=payload).status_code == 201
    duplicate = client.post("/api/v1/products", json=payload)
    assert duplicate.status_code == 409
