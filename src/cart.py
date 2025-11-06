class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, product, qty):
        if qty > product['stock']:
            print("Not Enough stock available. ")
            return

        for item in self.items:
            if item['id'] == product['id']:
                item['qty'] += qty
                print(f"Updated {product['name']} quantity to {item['qty']}")
                return

        self.items.append({
            'id': product['id'],
            'name': product['name'],
            'price': product['price'],
            'qty': qty
        })
        print(f"{product['name']} added to cart.")

    def remove_item(self, pid):
        for item in self.items:
            if item['id'] == pid:
                self.items.remove(item)
                print(f"🗑️ Removed {item['name']} from cart.")
            return
        print("Item not found in cart.")

    def view_cart(self):
        if not self.items:
            print("Cart is empty.")
            return
        total = 0
        print("\nYour Cart:")
        for item in self.items:
            subtotal = item['price'] * item['qty']
            total += subtotal
            print(f"{item['name']} x ({item['qty']}) = {subtotal}")
        print(f"Total: ₹{total}")
