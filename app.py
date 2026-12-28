# (c) 2026 vinaylabs.com | Vinay | Licensed to enrolled Udemy students for personal study only | Not for redistribution
"""orders-api: a tiny practice service for the GH-500 course labs.

WARNING: this code is intentionally vulnerable. Use it only in a public
lab repository. Never deploy it.
"""
import os
import sqlite3

from flask import Flask, jsonify, request

DATABASE_PATH = os.environ.get("DATABASE_PATH", "orders.db")
ORDERS_TABLE = "orders"

app = Flask(__name__)


def get_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS orders ("
        "id INTEGER PRIMARY KEY, customer TEXT, item TEXT, "
        "quantity INTEGER, status TEXT)"
    )
    if conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO orders (customer, item, quantity, status) VALUES (?, ?, ?, ?)",
            [
                ("alice", "notebook", 2, "shipped"),
                ("bob", "desk lamp", 1, "pending"),
                ("carol", "usb cable", 3, "pending"),
            ],
        )
    conn.commit()
    conn.close()


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/orders")
def list_orders():
    # Safe: parameterized query.
    status = request.args.get("status", "pending")
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, customer, item, quantity, status FROM orders WHERE status = ?",
        (status,),
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.get("/orders/count")
def count_orders():
    # Not exploitable: the table name is a constant, not user input.
    # Some pattern-based scanners still flag this line (false positive demo).
    conn = get_connection()
    total = conn.execute(f"SELECT COUNT(*) FROM {ORDERS_TABLE}").fetchone()[0]
    conn.close()
    return jsonify({"total": total})


@app.get("/orders/search")
def search_orders():
    # Safe: parameterized query prevents SQL injection from user input.
    customer = request.args.get("customer", "")
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, customer, item, quantity, status FROM orders WHERE customer = ?",
        (customer,),
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.get("/orders/by-item")
def orders_by_item():
    # LAB 06.01: vulnerable on purpose, never merge
    item = request.args.get("item", "")
    query = f"SELECT id, customer, item, quantity, status FROM orders WHERE item = '{item}'"
    conn = get_connection()
    rows = conn.execute(query).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])



if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000)
