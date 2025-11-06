from src.product import update_stock
from src.db import get_connection


def checkout_process(cart):
    if not cart.items:
        print("🛒 Your cart is empty.")
        return

    subtotal = sum(float(item['price']) * int(item['qty']) for item in cart.items)
    tax = subtotal * 0.05
    total = subtotal + tax

    print("\n===== BILL =====")
    for item in cart.items:
        print(f"{item['name']} x {item['qty']} = ₹{item['price'] * item['qty']}")
    print(f"Subtotal: ₹{subtotal}")
    print(f"Tax (5%): ₹{tax}")
    print(f"Total: ₹{total}")
    print("================")

    payment = float(input("Enter payment amount: ₹"))
    if payment < total:
        print("❌ Insufficient amount.")
        return

    change = payment - total
    print(f"✅ Payment successful! Change: ₹{round(change, 2)}")

    # Update stock
    for item in cart.items:
        update_stock(item['id'], item['qty'])

    # Record sale
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO sales (total_amount) VALUES (%s)", (total,))
    conn.commit()
    conn.close()

    print("🧾 Sale recorded in database.")
