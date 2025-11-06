from src.db import get_connection

def list_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, price, stock FROM products")
    products = cur.fetchall()
    conn.close()
    return products

def get_product(pid):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM products WHERE id = %s", (pid,))
    product = cur.fetchone()
    conn.close()
    return product

def update_stock(pid, qty_sold):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE products SET stock = stock - %s WHERE id = %s", (qty_sold, pid))
    conn.commit()
    conn.close()
