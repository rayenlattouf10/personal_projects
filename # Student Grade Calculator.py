# Student Grade Calculator

def get_grade(subject):
    while True:
        try:
            grade = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= grade <= 100:
                return grade
            else:
                print("Invalid input! Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def calculate_result():
    subjects = ["Math", "English", "Science", "History", "Computer"]

    total = 0

    for subject in subjects:
        total += get_grade(subject)

    average = total / len(subjects)

    # Determine grade
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    print("\n----- Result -----")
    print(f"Total Marks : {total}")
    print(f"Average     : {average:.2f}")
    print(f"Grade       : {grade}")
    print("------------------")


def main():
    while True:
        name = input("\nEnter student name: ")
        print(f"\nEntering marks for {name}")
        calculate_result()

        choice = input("\nDo you want to enter another student? (Y/N): ").upper()

        if choice != "Y":
            print("Program ended.")
            break


# Start the program
main()