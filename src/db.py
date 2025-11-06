import mysql.connector as mysql


def get_connection():
    # Step 1: connect without specifying a database
    conn = mysql.connect(
        host="localhost",
        user="root",
        password="password"
    )
    cursor = conn.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS checkout_app")

    cursor.close()
    conn.close()

    conn = mysql.connect(
        host="localhost",
        user="root",
        password="password",
        database="checkout_app"
    )
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) UNIQUE,
            price DECIMAL(10,2),
            stock INT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INT AUTO_INCREMENT PRIMARY KEY,
            total_amount DECIMAL(10,2),
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def seed_products():
    conn = get_connection()
    cur = conn.cursor()

    products = [
        ("Apple", 30.00, 20),
        ("Banana", 10.00, 30),
        ("Milk", 50.00, 10)
    ]

    for name, price, stock in products:
        try:
            cur.execute("INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)", (name, price, stock))
        except mysql.errors.IntegrityError:
            # Product already exists
            pass

    conn.commit()
    conn.close()

get_connection()
init_db()
seed_products()
