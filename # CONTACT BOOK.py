#      CONTACT BOOK


import json

contacts = {}

# Add Contact
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    print("Contact added successfully!\n")

# Search Contact
def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print("Contact not found.")

# View All Contacts
def view_contacts():
    if len(contacts) == 0:
        print("No contacts available.")
    else:
        print("\n----- Contact List -----")
        for name, phone in contacts.items():
            print(f"{name}: {phone}")

# Delete Contact
def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print("Contact deleted.")
    else:
        print("Contact not found.")

# Bonus: Save to JSON
def save_contacts():
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)
    print("Contacts saved to contacts.json")

# Main Menu
def main():
    while True:
        print("\n========== CONTACT BOOK ==========")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. View Contacts")
        print("4. Delete Contact")
        print("5. Save to JSON")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            view_contacts()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            save_contacts()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()