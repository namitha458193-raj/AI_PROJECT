# Canteen Food Checking Program

# Foods available in canteen
menu = {
    "idli": {"price": 30, "available": True, "time": "Morning"},
    "dosa": {"price": 50, "available": True, "time": "Morning"},
    "meals": {"price": 80, "available": True, "time": "Afternoon"},
    "fried rice": {"price": 70, "available": True, "time": "Afternoon"},
    "tea": {"price": 10, "available": True, "time": "All Day"},
    "coffee": {"price": 15, "available": True, "time": "All Day"},
    "samosa": {"price": 20, "available": False, "time": "Evening"},
    "puff": {"price": 25, "available": True, "time": "Evening"},
}

print("=== WELCOME TO COLLEGE CANTEEN ===")

# Student details
name = input("Enter student name: ")
roll = input("Enter roll number: ")

print(f"\nHello {name} ({roll})! Welcome.")
print("\n--- TODAY'S MENU ---")
for food, details in menu.items():
    status = "Available" if details["available"] else "Not Available"
    print(f"{food} - Rs.{details['price']} - {status} - {details['time']}")

# Checking food
print("\n--- CHECK FOOD ---")
choice = input("What food do you want? ").lower()

if choice in menu:
    item = menu[choice]
    print(f"\nFood: {choice}")
    print(f"Price: Rs.{item['price']}")
    print(f"Time: {item['time']}")
    if item["available"]:
        print("Status: YES, Available. You can order.")
    else:
        print("Status: SORRY, Not Available Today.")
else:
    print("Sorry, This food is not in canteen.")