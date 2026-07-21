#       BANKING SYSTEM
# ============================

import json

account = {
    "balance": 0,
    "transactions": []
}


# Deposit Money
def deposit():
    try:
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            account["balance"] += amount
            account["transactions"].append(
                f"Deposited: ${amount:.2f}"
            )
            print("Deposit successful!")
        else:
            print("Amount must be positive.")

    except ValueError:
        print("Invalid amount.")


# Withdraw Money
def withdraw():
    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Amount must be positive.")

        elif amount > account["balance"]:
            print("❌ Insufficient funds! Withdrawal denied.")

        else:
            account["balance"] -= amount
            account["transactions"].append(
                f"Withdrawn: ${amount:.2f}"
            )
            print("Withdrawal successful!")

    except ValueError:
        print("Invalid amount.")


# Check Balance
def check_balance():
    print(f"\nCurrent Balance: ${account['balance']:.2f}")


# View Transaction History
def transaction_history():
    if len(account["transactions"]) == 0:
        print("No transactions yet.")
    else:
        print("\n====== TRANSACTION HISTORY ======")
        for transaction in account["transactions"]:
            print(transaction)


# Save Data (Bonus)
def save_data():
    with open("bank_data.json", "w") as file:
        json.dump(account, file, indent=4)

    print("Account data saved successfully.")


# Load Data (Bonus)
def load_data():
    global account

    try:
        with open("bank_data.json", "r") as file:
            account = json.load(file)
            print("Account data loaded.")

    except FileNotFoundError:
        print("No saved data found. Starting new account.")


# Main Menu
def main():

    load_data()

    while True:
        print("\n==============================")
        print("       BANKING SYSTEM")
        print("==============================")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Save Data")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            deposit()

        elif choice == "2":
            withdraw()

        elif choice == "3":
            check_balance()

        elif choice == "4":
            transaction_history()

        elif choice == "5":
            save_data()

        elif choice == "6":
            save_data()
            print("Thank you for using the bank system!")
            break

        else:
            print("Invalid choice.")


main()