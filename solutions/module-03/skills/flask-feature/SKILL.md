---
name: flask-feature
description: >
  Scaffolds a complete feature for the Flask + SQLite workshop application,
  including table schema, dataclass model, GET/POST routes, seed data, and
  pytest tests. Use when asked to add a new entity or resource to the app.
---

# Flask Feature Scaffolding

Use this skill when adding a new entity/resource to the workshop application.

## Architecture

```
schema.sql     → Table definitions (DDL)
models.py      → Dataclass per entity with to_dict()
database.py    → Seed data in _seed_data()
app.py         → GET (list + filter) and POST (create + validate) routes
test_app.py    → Test class per entity
```

## Step-by-Step Workflow

### 1. Define the Table (`schema.sql`)

Add a `CREATE TABLE IF NOT EXISTS` statement:

```sql
CREATE TABLE IF NOT EXISTS <entity_plural> (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    -- entity-specific columns here --
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
```

- Use `snake_case` for table and column names.
- Add appropriate `CHECK` constraints for enums and numeric ranges.
- Add `NOT NULL` unless the column is genuinely optional.
- Add indexes on foreign key columns and frequently filtered columns.

### 2. Add the Model (`models.py`)

```python
@dataclass
class EntityName:
    id: int
    # fields matching the table columns
    created_at: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            # all fields
            "created_at": self.created_at,
        }
```

### 3. Add Routes (`app.py`)

**GET (list)** — with optional query parameter filter:

```python
@app.route('/api/<entity_plural>', methods=['GET'])
def list_<entity_plural>():
    filter_value = request.args.get('<filter_field>')
    conn = get_db()
    try:
        if filter_value:
            rows = conn.execute(
                "SELECT * FROM <entity_plural> WHERE <filter_field> = ? ORDER BY <sort_field>",
                (filter_value,),
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM <entity_plural> ORDER BY <sort_field>").fetchall()
        return jsonify([dict(r) for r in rows])
    finally:
        conn.close()
```

**POST (create)** — with validation:

```python
@app.route('/api/<entity_plural>', methods=['POST'])
def create_<entity_singular>():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    required = ("<field1>", "<field2>")
    missing = [f for f in required if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    conn = get_db()
    try:
        cursor = conn.execute(
            "INSERT INTO <entity_plural> (<fields>) VALUES (?, ?)",
            (data["<field1>"], data["<field2>"]),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM <entity_plural> WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return jsonify(dict(row)), 201
    finally:
        conn.close()
```

### 4. Add Seed Data (`database.py`)

Add sample rows in the `_seed_data()` function using `executemany`.

### 5. Write Tests (`test_app.py`)

```python
class TestEntityAPI:
    def test_list_entities(self, client):
        resp = client.get("/api/<entity_plural>")
        assert resp.status_code == 200
        data = resp.get_json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_list_entities_by_filter(self, client):
        resp = client.get("/api/<entity_plural>?<filter>=<value>")
        data = resp.get_json()
        assert all(item["<filter>"] == "<value>" for item in data)

    def test_create_entity(self, client):
        payload = {"<field1>": "Test", "<field2>": "Value"}
        resp = client.post("/api/<entity_plural>", json=payload)
        assert resp.status_code == 201

    def test_create_entity_missing_fields(self, client):
        resp = client.post("/api/<entity_plural>", json={"<field1>": "Incomplete"})
        assert resp.status_code == 400
```

### 6. Verify

Run `python -m pytest test_app.py -v` and confirm all tests pass.

## Naming Conventions

- Table names: `snake_case`, plural (e.g., `product_categories`)
- Column names: `snake_case` (e.g., `created_at`, `product_id`)
- Python variables/functions: `snake_case`
- Dataclass names: `PascalCase`, singular (e.g., `ProductCategory`)
- Route paths: `/api/<entity_plural>` (e.g., `/api/product_categories`)
- Test classes: `Test<Entity>API` (e.g., `TestProductCategoryAPI`)

## Checklist

- [ ] Table created in `schema.sql` with constraints and indexes
- [ ] Dataclass added to `models.py` with `to_dict()`
- [ ] GET and POST routes added to `app.py`
- [ ] Seed data added to `database.py`
- [ ] Tests cover: list all, filter, create success, create validation error
- [ ] All tests pass
