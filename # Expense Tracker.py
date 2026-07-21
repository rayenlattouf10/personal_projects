# Expense Tracker

def record_expenses():
    expenses = []

    while True:
        entry = input("Enter expense (or 'done' to finish): ")

        if entry.lower() == "done":
            break

        try:
            amount = float(entry)
            if amount >= 0:
                expenses.append(amount)
            else:
                print("Expense cannot be negative.")
        except ValueError:
            print("Please enter a valid number.")

    return expenses


def show_summary(expenses):
    if len(expenses) == 0:
        print("No expenses entered.")
        return

    total = sum(expenses)
    highest = max(expenses)
    lowest = min(expenses)
    average = total / len(expenses)

    print("\n----- Expense Summary -----")
    print("Expenses:", expenses)
    print("Total   :", total)
    print("Highest :", highest)
    print("Lowest  :", lowest)
    print("Average :", round(average, 2))

    # Bonus: Save to text file
    with open("expenses.txt", "w") as file:
        file.write("Expense Tracker Report\n")
        file.write("----------------------\n")
        file.write(f"Expenses: {expenses}\n")
        file.write(f"Total: {total}\n")
        file.write(f"Highest: {highest}\n")
        file.write(f"Lowest: {lowest}\n")
        file.write(f"Average: {average:.2f}\n")

    print("\nReport saved to 'expenses.txt'")


def main():
    expenses = record_expenses()
    show_summary(expenses)


main()