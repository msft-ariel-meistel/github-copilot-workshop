"""Database initialization and connection helpers for the Flask workshop app."""

import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "instance" / "workshop.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def get_db() -> sqlite3.Connection:
    """Return a new database connection with row factory enabled."""
    DATABASE_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(str(DATABASE_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    """Create tables from schema.sql and insert seed data if the DB is empty."""
    conn = get_db()
    try:
        with open(SCHEMA_PATH) as f:
            conn.executescript(f.read())

        row = conn.execute("SELECT COUNT(*) AS cnt FROM products").fetchone()
        if row["cnt"] == 0:
            _seed_data(conn)

        conn.commit()
    finally:
        conn.close()


def _seed_data(conn: sqlite3.Connection) -> None:
    """Insert sample data for the workshop."""
    products = [
        ("Mechanical Keyboard", "Electronics", 89.99, 45, "keyboard.jpg"),
        ("Wireless Mouse", "Electronics", 34.99, 120, "mouse.jpg"),
        ("USB-C Hub", "Accessories", 49.99, 78, "usbhub.jpg"),
        ("Monitor Stand", "Furniture", 129.99, 22, "monitorstand.jpg"),
        ("Desk Lamp", "Furniture", 44.99, 55, "desklamp.jpg"),
        ("Webcam HD", "Electronics", 74.99, 63, "webcam.jpg"),
        ("Cable Management Kit", "Accessories", 19.99, 200, "cableset.jpg"),
        ("Laptop Stand", "Furniture", 59.99, 40, "laptopstand.jpg"),
    ]
    conn.executemany(
        "INSERT INTO products (name, category, price, stock, image) VALUES (?, ?, ?, ?, ?)",
        products,
    )

    orders = [
        (1, 2, "confirmed"),
        (3, 1, "shipped"),
        (2, 5, "pending"),
        (5, 1, "delivered"),
        (4, 3, "pending"),
    ]
    conn.executemany(
        "INSERT INTO orders (product_id, quantity, status) VALUES (?, ?, ?)",
        orders,
    )
