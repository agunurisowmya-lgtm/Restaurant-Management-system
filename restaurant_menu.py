# restaurant_menu.py

# Restaurant food menu
food_menu = {
    1: {"name": "Idli", "price": 30},
    2: {"name": "Dosa", "price": 50},
    3: {"name": "Poori", "price": 40},
    4: {"name": "Veg Meals", "price": 100},
    5: {"name": "Chicken Biryani", "price": 180},
    6: {"name": "Veg Biryani", "price": 120},
    7: {"name": "Fried Rice", "price": 90},
    8: {"name": "Tea", "price": 15},
    9: {"name": "Coffee", "price": 20},
}


def display_menu():
    """Display all available food items and prices."""
    print("\n========== RESTAURANT FOOD MENU ==========")
    print("{:<10} {:<25} {:<10}".format("Item No", "Food Name", "Price"))
    print("-" * 48)

    for item_id, item in food_menu.items():
        print("{:<10} {:<25} Rs.{:<10}".format(
            item_id, item["name"], item["price"]
        ))

    print("-" * 48)
