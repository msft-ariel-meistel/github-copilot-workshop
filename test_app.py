"""Basic tests for the Flask workshop application."""

import json
import pytest

from app import app
from database import get_db, init_db, DATABASE_PATH


@pytest.fixture(autouse=True)
def fresh_db(tmp_path, monkeypatch):
    """Use a temporary database for every test."""
    db_path = tmp_path / "test.db"
    import database
    monkeypatch.setattr(database, "DATABASE_PATH", db_path)
    init_db()
    yield


@pytest.fixture()
def client():
    """Flask test client."""
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


# ── Page routes ──────────────────────────────────────────────────────────────

class TestPages:
    def test_homepage_returns_200(self, client):
        resp = client.get("/")
        assert resp.status_code == 200

    def test_orders_page_returns_200(self, client):
        resp = client.get("/orders")
        assert resp.status_code == 200

    def test_about_returns_200(self, client):
        resp = client.get("/about")
        assert resp.status_code == 200


# ── Products API ─────────────────────────────────────────────────────────────

class TestProductsAPI:
    def test_list_products(self, client):
        resp = client.get("/api/products")
        assert resp.status_code == 200
        data = resp.get_json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_list_products_by_category(self, client):
        resp = client.get("/api/products?category=Electronics")
        data = resp.get_json()
        assert all(p["category"] == "Electronics" for p in data)

    def test_get_product(self, client):
        resp = client.get("/api/products/1")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["id"] == 1

    def test_get_product_not_found(self, client):
        resp = client.get("/api/products/9999")
        assert resp.status_code == 404

    def test_create_product(self, client):
        payload = {"name": "Test Widget", "category": "Test", "price": 9.99, "stock": 10}
        resp = client.post("/api/products", json=payload)
        assert resp.status_code == 201
        data = resp.get_json()
        assert data["name"] == "Test Widget"

    def test_create_product_missing_fields(self, client):
        resp = client.post("/api/products", json={"name": "Incomplete"})
        assert resp.status_code == 400


# ── Orders API ───────────────────────────────────────────────────────────────

class TestOrdersAPI:
    def test_list_orders(self, client):
        resp = client.get("/api/orders")
        assert resp.status_code == 200
        data = resp.get_json()
        assert isinstance(data, list)

    def test_list_orders_by_status(self, client):
        resp = client.get("/api/orders?status=pending")
        data = resp.get_json()
        assert all(o["status"] == "pending" for o in data)

    def test_create_order(self, client):
        resp = client.post("/api/orders", json={"product_id": 1, "quantity": 1})
        assert resp.status_code == 201
        data = resp.get_json()
        assert data["status"] == "pending"

    def test_create_order_product_not_found(self, client):
        resp = client.post("/api/orders", json={"product_id": 9999, "quantity": 1})
        assert resp.status_code == 404

    def test_create_order_insufficient_stock(self, client):
        resp = client.post("/api/orders", json={"product_id": 1, "quantity": 99999})
        assert resp.status_code == 409

    def test_create_order_missing_fields(self, client):
        resp = client.post("/api/orders", json={"product_id": 1})
        assert resp.status_code == 400
