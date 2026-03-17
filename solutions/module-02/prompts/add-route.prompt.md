---
description: 'Scaffold a new Flask API endpoint with tests and seed data'
agent: agent
tools: ['edit', 'search', 'read', 'runCommands', 'runTests']
---

# Add a REST API Endpoint

Scaffold a complete CRUD endpoint for the resource specified by the user.

## Steps

1. **Schema**: Add a `CREATE TABLE` statement to `schema.sql` following existing patterns (INTEGER PRIMARY KEY AUTOINCREMENT, created_at default, appropriate CHECK constraints).
2. **Model**: Add a `@dataclass` to `models.py` with a `to_dict()` method.
3. **Routes**: Add GET (list all, with optional query param filter) and POST (create, with JSON validation) routes to `app.py` following the existing pattern (parameterized SQL, try/finally for connection, consistent error format).
4. **Seed data**: Add sample rows in the `_seed_data()` function of `database.py`.
5. **Tests**: Add a test class in `test_app.py` with tests for: list all, filter, create success, create with missing fields.
6. **Run tests**: Execute `python -m pytest test_app.py -v` and fix any failures.

Reference [app.py](../../app.py) and [test_app.py](../../test_app.py) for existing patterns.
