from src.db import init_db, seed_products
from src.product import list_products, get_product
from src.cart import Cart
from src.checkout import checkout_process

def main():
    print("Welcome to the Mini Checkout App(MySQL Edition!")
    init_db()
    seed_products()
    cart = Cart()

    print(list_products())
    while True:
        print("\nAvailable Products:")
        for prod in list_products():
            print(f"{prod[0]}. {prod[1]} - ₹{prod[2]} (Stock: {prod[3]})")

        print("\nOptions:")
        print("1. Add to cart")
        print("2. View cart")
        print("3. Remove from cart")
        print("4. Checkout")
        print("5. EXit")

        choice = input("Enter your choice:")

        if choice == '1':
            pid = int(input("Enter product ID: "))
            qty = int(input("Enter quantity: "))

            product = get_product(pid)

            if product:
                cart.add_item(product, qty)
            else:
                print("❌ Invalid product ID.")

        elif choice == '2':
            cart.view_cart()


        elif choice == '3':
            pid = int(input("Enter product ID to remove:"))
            cart.remove_item(pid)

        elif choice == '4':
            print("choice 4")
            checkout_process(cart)

        elif choice == "5":
            print("👋 Exiting the app. Goodbye!")
            break

        else:
            print("❌ Invalid choice, please try again.")
main()
