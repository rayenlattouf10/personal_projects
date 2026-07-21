#    INVENTORY MANAGEMENT SYSTEM


import json

inventory = {}



def load_inventory():
    global inventory
    try:
        with open("inventory.json", "r") as file:
            inventory = json.load(file)
    except FileNotFoundError:
        inventory = {}



def save_inventory():
    with open("inventory.json", "w") as file:
        json.dump(inventory, file, indent=4)



def add_product():
    name = input("Enter product name: ")

    if name in inventory:
        print("Product already exists.")
        return

    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    inventory[name] = {
        "price": price,
        "quantity": quantity
    }

    print("Product added successfully!")


# View Inventory
def view_inventory():
    if len(inventory) == 0:
        print("Inventory is empty.")
        return

    print("\n========== INVENTORY ==========")

    for name, details in inventory.items():
        print(f"{name}")
        print(f" Price: ${details['price']:.2f}")
        print(f" Quantity: {details['quantity']}")
        print("---------------------------")


# Update Quantity
def update_quantity():
    name = input("Enter product name: ")

    if name in inventory:
        quantity = int(input("Enter new quantity: "))
        inventory[name]["quantity"] = quantity
        print("Quantity updated.")
    else:
        print("Product not found.")


def record_sale():
    name = input("Enter product name sold: ")

    if name not in inventory:
        print("Product not found.")
        return

    amount = int(input("Quantity sold: "))

    if amount <= inventory[name]["quantity"]:
        inventory[name]["quantity"] -= amount
        print("Sale recorded.")
    else:
        print("Not enough stock available.")


# Inventory Value
def inventory_value():
    total = 0

    for product in inventory.values():
        total += product["price"] * product["quantity"]

    print(f"\nTotal Inventory Value: ${total:.2f}")



def out_of_stock():
    print("\n====== OUT OF STOCK ======")

    found = False

    for name, product in inventory.items():
        if product["quantity"] == 0:
            print(name)
            found = True

    if not found:
        print("No out-of-stock items.")



def main():

    load_inventory()

    while True:

        print("\n==============================")
        print("   INVENTORY MANAGEMENT")
        print("==============================")
        print("1. Add Product")
        print("2. View Inventory")
        print("3. Update Quantity")
        print("4. Record Sale")
        print("5. Inventory Value")
        print("6. Out of Stock Report")
        print("7. Save")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            view_inventory()

        elif choice == "3":
            update_quantity()

        elif choice == "4":
            record_sale()

        elif choice == "5":
            inventory_value()

        elif choice == "6":
            out_of_stock()

        elif choice == "7":
            save_inventory()
            print("Inventory saved.")

        elif choice == "8":
            save_inventory()
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


main()