"""
DevSupply — Developer Equipment Shop
A Flask + SQLite application used as a hands-on vehicle for the
GitHub Copilot deep-dive workshop.
"""

from flask import Flask, render_template, request, jsonify

from database import get_db, init_db

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Initialise the database on first import (creates tables + seed data)
# ---------------------------------------------------------------------------
init_db()


# ---------------------------------------------------------------------------
# Page routes — render data from the database
# ---------------------------------------------------------------------------

@app.route('/')
def index():
    """Homepage showing featured products from the database."""
    conn = get_db()
    try:
        products = conn.execute(
            "SELECT * FROM products ORDER BY stock DESC LIMIT 6"
        ).fetchall()
        stats = conn.execute(
            "SELECT COUNT(*) AS total, SUM(stock) AS total_stock FROM products"
        ).fetchone()
        return render_template('index.html', products=products, stats=stats)
    finally:
        conn.close()


@app.route('/orders')
def orders_page():
    """Page showing recent orders with product names."""
    conn = get_db()
    try:
        orders = conn.execute(
            """SELECT o.id, o.quantity, o.status, o.created_at,
                      p.name AS product_name, p.price
               FROM orders o
               JOIN products p ON o.product_id = p.id
               ORDER BY o.created_at DESC"""
        ).fetchall()
        return render_template('orders.html', orders=orders)
    finally:
        conn.close()


@app.route('/about')
def about():
    """About page for the shop."""
    return render_template('about.html')


# ---------------------------------------------------------------------------
# API: Products
# ---------------------------------------------------------------------------

@app.route('/api/products', methods=['GET'])
def list_products():
    """Return all products, optionally filtered by category."""
    category = request.args.get('category')
    conn = get_db()
    try:
        if category:
            rows = conn.execute(
                "SELECT * FROM products WHERE category = ? ORDER BY name",
                (category,),
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM products ORDER BY name").fetchall()
        return jsonify([dict(r) for r in rows])
    finally:
        conn.close()


@app.route('/api/products', methods=['POST'])
def create_product():
    """Create a new product. Expects JSON body with name, category, price, stock."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    required = ("name", "category", "price")
    missing = [f for f in required if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    conn = get_db()
    try:
        cursor = conn.execute(
            "INSERT INTO products (name, category, price, stock) VALUES (?, ?, ?, ?)",
            (data["name"], data["category"], float(data["price"]), int(data.get("stock", 0))),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM products WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return jsonify(dict(row)), 201
    finally:
        conn.close()


@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id: int):
    """Return a single product by ID."""
    conn = get_db()
    try:
        row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        if row is None:
            return jsonify({"error": "Product not found"}), 404
        return jsonify(dict(row))
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# API: Orders
# ---------------------------------------------------------------------------

@app.route('/api/orders', methods=['GET'])
def list_orders():
    """Return all orders, optionally filtered by status."""
    status = request.args.get('status')
    conn = get_db()
    try:
        if status:
            rows = conn.execute(
                "SELECT * FROM orders WHERE status = ? ORDER BY created_at DESC",
                (status,),
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM orders ORDER BY created_at DESC").fetchall()
        return jsonify([dict(r) for r in rows])
    finally:
        conn.close()


@app.route('/api/orders', methods=['POST'])
def create_order():
    """Create a new order. Expects JSON body with product_id and quantity."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    required = ("product_id", "quantity")
    missing = [f for f in required if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    conn = get_db()
    try:
        product = conn.execute(
            "SELECT * FROM products WHERE id = ?", (int(data["product_id"]),)
        ).fetchone()
        if product is None:
            return jsonify({"error": "Product not found"}), 404

        quantity = int(data["quantity"])
        if quantity <= 0:
            return jsonify({"error": "Quantity must be positive"}), 400
        if product["stock"] < quantity:
            return jsonify({"error": "Insufficient stock"}), 409

        conn.execute(
            "UPDATE products SET stock = stock - ? WHERE id = ?",
            (quantity, product["id"]),
        )
        cursor = conn.execute(
            "INSERT INTO orders (product_id, quantity, status) VALUES (?, ?, 'pending')",
            (product["id"], quantity),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM orders WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return jsonify(dict(row)), 201
    finally:
        conn.close()


if __name__ == '__main__':
    # Debug mode should only be enabled in development
    # Set to False in production environments
    import os
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)
