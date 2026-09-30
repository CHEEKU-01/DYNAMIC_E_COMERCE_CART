from data.products import products
from src.cart import cart, add_item, remove_item, calculate_total
from src.tax import calculate_tax


while True:
    print("\n===== E-COMMERCE CART =====")
    print("1. View Products")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. View Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # View Products
    if choice == "1":
        print("\n===== AVAILABLE PRODUCTS =====")

        number = 1

        for product, price in products.items():
            print(number, ".", product, "₹", price)
            number = number + 1

    # Add Item
    elif choice == "2":
        product = input("Enter product name: ").lower()

        if product in products:
            try:
                quantity = int(input("Enter quantity: "))

                if quantity > 0:
                    add_item(product, quantity)
                    print(product, "x", quantity, "added to cart.")
                else:
                    print("Quantity must be greater than 0.")

            except ValueError:
                print("Please enter a valid number.")

        else:
            print("Product not found.")

    # Remove Item
    elif choice == "3":
        product = input("Enter product name: ").lower()

        found = False

        for item in cart:
            if item[0] == product:
                remove_item(product)
                print(product, "removed from cart.")
                found = True
                break

        if not found:
            print("Product is not in cart.")

    # View Cart
    elif choice == "4":
        print("\n===== YOUR CART =====")

        if len(cart) == 0:
            print("Cart is empty.")
        else:
            for item in cart:
                product = item[0]
                quantity = item[1]
                price = products[product]
                item_total = price * quantity

                print(
                    product,
                    "x", quantity,
                    "₹", item_total
                )

    # Checkout
    elif choice == "5":
        if len(cart) == 0:
            print("\nCart is empty. Add some products first.")
        else:
            subtotal = calculate_total()
            tax = calculate_tax(subtotal)
            total = subtotal + tax

            print("\n===== CHECKOUT =====")
            print("Subtotal:", subtotal)
            print("Tax (5%):", tax)
            print("Final Total:", total)

    # Exit
    elif choice == "6":
        print("Thank you for shopping!")
        break

    # Invalid Choice
    else:
        print("Invalid choice. Please select 1-6.")