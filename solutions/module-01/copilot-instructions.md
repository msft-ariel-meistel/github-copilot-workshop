# Workshop Application — Project Context

This is a Flask 3.x web application with SQLite persistence via the Python `sqlite3` standard library.

## Technology Stack

- **Runtime:** Python 3.11+
- **Framework:** Flask 3.x with Jinja2 templates
- **Database:** SQLite, accessed through `sqlite3` (no ORM)
- **Testing:** pytest with the Flask test client
- **Formatting:** ruff

## Project Structure

- `app.py` — Flask application with page routes and REST API endpoints
- `database.py` — Database initialization, connection helper, seed data
- `models.py` — Dataclass definitions for database entities
- `schema.sql` — Table definitions and indexes
- `test_app.py` — pytest test suite
- `templates/` — Jinja2 HTML templates
- `static/css/` — Stylesheets

## Coding Conventions

- Follow PEP 8 for all Python code.
- Use type hints for all function signatures.
- Use f-strings for string formatting.
- Use `with` statements or try/finally for database connections.
- Keep Flask routes thin — validation and response formatting only. Extract complex logic into separate functions.
- Use parameterized SQL queries — never use string formatting for SQL.
- snake_case for all Python identifiers and SQL column/table names.
- Consistent JSON error format: `{"error": "descriptive message"}`.
- HTTP status codes: 200 (success), 201 (created), 400 (bad request), 404 (not found), 409 (conflict).

## Testing

- Use pytest with the Flask test client.
- Group related tests in classes (e.g., `TestProductsAPI`).
- Use fixtures for database setup and test client.
- Cover happy paths, error cases, and edge cases.
