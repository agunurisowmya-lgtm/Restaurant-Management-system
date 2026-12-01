# main.py
# Day 1: Restaurant Management Console Application
# Core Python concepts: functions, modules, loops, validation,
# exception handling, dictionaries, and file handling.

import restaurant_menu
from datetime import datetime

cart = {}


def get_positive_integer(message):
    """Read and validate a positive integer from the user."""
    while True:
        try:
            value = int(input(message))
            if value <= 0:
                print("Please enter a number greater than zero.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def show_food_menu():
    restaurant_menu.display_menu()


def add_to_cart():
    show_food_menu()
    item_id = get_positive_integer("\nEnter food item number: ")

    if item_id not in restaurant_menu.food_menu:
        print("Food item not available.")
        return

    quantity = get_positive_integer("Enter quantity: ")
    item = restaurant_menu.food_menu[item_id]

    if item_id in cart:
        cart[item_id]["quantity"] += quantity
    else:
        cart[item_id] = {
            "name": item["name"],
            "price": item["price"],
            "quantity": quantity,
        }

    print(f'{item["name"]} added to cart successfully.')


def view_cart():
    if not cart:
        print("\nYour cart is empty.")
        return

    print("\n========== YOUR SHOPPING CART ==========")
    print("{:<22} {:<10} {:<12}".format("Food", "Quantity", "Amount"))
    print("-" * 46)

    total = 0
    for item in cart.values():
        amount = item["price"] * item["quantity"]
        total += amount
        print("{:<22} {:<10} Rs.{:<10}".format(
            item["name"], item["quantity"], amount
        ))

    print("-" * 46)
    print(f"Total Amount: Rs. {total}")


def update_quantity():
    if not cart:
        print("Your cart is empty.")
        return

    view_cart()
    item_id = get_positive_integer("\nEnter menu item number to update: ")

    if item_id not in cart:
        print("That item is not in your cart.")
        return

    quantity = get_positive_integer("Enter new quantity: ")
    cart[item_id]["quantity"] = quantity
    print("Quantity updated successfully.")

 
def remove_from_cart():
    if not cart:
        print("Your cart is empty.")
        return

    view_cart()
    item_id = get_positive_integer("\nEnter menu item number to remove: ")

    if item_id in cart:
        removed_item = cart.pop(item_id)
        print(f'{removed_item["name"]} removed from cart.')
    else:
        print("That item is not in your cart.")


def checkout():
    if not cart:
        print("Your cart is empty. Add items before checkout.")
        return

    customer_name = input("\nEnter customer name: ").strip()
    if not customer_name:
        print("Customer name cannot be empty.")
        return

    order_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    total = 0

    bill_lines = [
        "\n========== RESTAURANT BILL ==========",
        f"Customer Name: {customer_name}",
        f"Date: {order_time}",
        "-" * 45,
    ]

    for item in cart.values():
        amount = item["price"] * item["quantity"]
        total += amount
        bill_lines.append(
            f'{item["name"]} x {item["quantity"]} = Rs. {amount}'
        )

    bill_lines.extend([
        "-" * 45,
        f"Total Bill: Rs. {total}",
        "Thank you! Visit Again.",
        "=" * 45,
    ])

    receipt = "\n".join(bill_lines)
    print(receipt)

    try:
        # Append mode keeps earlier orders in the same file.
        with open("orders.txt", "a", encoding="utf-8") as file:
            file.write(receipt + "\n")
        print("\nOrder saved successfully in orders.txt.")
        cart.clear()
    except OSError as error:
        print(f"Unable to save order: {error}")


def order_history():
    try:
        with open("orders.txt", "r", encoding="utf-8") as file:
            history = file.read()

        if history.strip():
            print("\n========== ORDER HISTORY ==========")
            print(history)
        else:
            print("No previous orders found.")
    except FileNotFoundError:
        print("No order history available yet.")
    except OSError as error:
        print(f"Unable to read order history: {error}")


def main():
    print("\n*************************************")
    print("     WELCOME TO PYTHON RESTAURANT")
    print("*************************************")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Display Food Menu")
        print("2. Add Food to Cart")
        print("3. View Cart")
        print("4. Update Quantity")
        print("5. Remove Food Item")
        print("6. Generate Bill / Checkout")
        print("7. View Order History")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            show_food_menu()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            update_quantity()
        elif choice == "5":
            remove_from_cart()
        elif choice == "6":
            checkout()
        elif choice == "7":
            order_history()
        elif choice == "8":
            print("\nThank you for visiting!")
            print("Application closed successfully.")
            break
        else:
            print("Invalid choice. Select an option from 1 to 8.")


if __name__ == "__main__":
    main()
