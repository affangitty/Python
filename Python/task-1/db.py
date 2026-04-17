import sqlite3
from config import DB_NAME

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id TEXT PRIMARY KEY,
        name TEXT,
        price REAL,
        last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_products(products):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for p in products:
        cursor.execute("""
        INSERT OR REPLACE INTO products (id, name, price)
        VALUES (?, ?, ?)
        """, (p["id"], p["name"], p["price"]))

    conn.commit()
    conn.close()


def get_all_products():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, price FROM products")
    rows = cursor.fetchall()
    conn.close()

    return {r[0]: {"name": r[1], "price": r[2]} for r in rows}