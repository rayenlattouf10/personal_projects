#      TO-DO LIST MANAGER


import json

tasks = []

# Add Task
def add_task():
    task = input("Enter a new task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")

# View Tasks
def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\n====== TO-DO LIST ======")
    for i, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else "✗"
        print(f"{i}. [{status}] {task['task']}")

# Complete Task
def complete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter task number to complete: "))
        tasks[number - 1]["completed"] = True
        print("Task marked as completed!")
    except (ValueError, IndexError):
        print("Invalid task number.")

# Remove Task
def remove_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter task number to remove: "))
        removed = tasks.pop(number - 1)
        print(f"Removed: {removed['task']}")
    except (ValueError, IndexError):
        print("Invalid task number.")

# Save to JSON
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)
    print("Tasks saved to tasks.json")

# Main Menu
def main():
    while True:
        print("\n========== TO-DO LIST ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Remove Task")
        print("5. Save to JSON")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            remove_task()
        elif choice == "5":
            save_tasks()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()