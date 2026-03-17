---
name: flask-testing
description: >
  Encodes pytest testing patterns for the DevSupply Flask + SQLite application.
  Use when asked to write, improve, or generate tests for Flask routes, API
  endpoints, or database logic.
---

# Flask Testing Patterns

Use this skill when writing or generating pytest tests for the DevSupply application.

## Test Infrastructure

The project uses two fixtures defined in `test_app.py`:

```python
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
```

- `fresh_db` runs automatically for every test — no manual setup needed.
- `client` provides the Flask test client for making HTTP requests.
- Tests use a **real temporary SQLite database** — do not mock the database.

## Test Structure

Group related tests in classes:

```python
class TestProductsAPI:
    def test_list_products(self, client):
        resp = client.get("/api/products")
        assert resp.status_code == 200
        data = resp.get_json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_create_product_missing_fields(self, client):
        resp = client.post("/api/products", json={"name": "Incomplete"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data
```

### Naming Conventions

- Test classes: `Test<Entity>API` or `Test<Feature>` (e.g., `TestOrdersAPI`, `TestPages`)
- Test methods: `test_<action>_<scenario>` (e.g., `test_create_order_insufficient_stock`)

## What to Test

For each API endpoint, cover:

| Category | Example |
|----------|---------|
| **Happy path** | List returns items, Create returns 201 |
| **Validation errors** | Missing required fields → 400 |
| **Not found** | Invalid ID → 404 |
| **Conflicts** | Insufficient stock → 409 |
| **Filtering** | Query param filters results correctly |
| **Edge cases** | Empty database, boundary values (price=0, stock=0) |

For page routes, assert:
- Status code 200
- Key content appears in `resp.data` (e.g., product names, order statuses)

## Assertion Style

- Always parse JSON: `data = resp.get_json()`
- Assert on specific field values, not just status codes
- Use `client.post(..., json={})` — never raw string bodies
- Check error responses include an `"error"` key

## Checklist

- [ ] Tests grouped in descriptive classes
- [ ] Happy path + error paths covered for each endpoint
- [ ] Assertions check data content, not just status codes
- [ ] All tests pass: `python -m pytest test_app.py -v`
