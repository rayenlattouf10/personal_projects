#     NUMBER GUESSING GAME


import random

def choose_difficulty():
    print("\nChoose Difficulty:")
    print("1. Easy   (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard   (1-500, 5 attempts)")

    choice = input("Enter choice: ")

    if choice == "1":
        return 50, 10
    elif choice == "2":
        return 100, 7
    elif choice == "3":
        return 500, 5
    else:
        print("Invalid choice. Defaulting to Medium.")
        return 100, 7


def play_game():
    maximum, max_attempts = choose_difficulty()

    number = random.randint(1, maximum)
    attempts = 0

    print(f"\nI picked a number between 1 and {maximum}.")
    print(f"You have {max_attempts} attempts.")

    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess < number:
                print("📉 Too low! Try a higher number.")

            elif guess > number:
                print("📈 Too high! Try a lower number.")

            else:
                print("🎉 Correct!")
                print(f"You guessed it in {attempts} attempts.")
                return

            print(f"Attempts left: {max_attempts - attempts}")

        except ValueError:
            print("Please enter a valid number.")

    print("\n💀 Game Over!")
    print(f"The correct number was {number}.")


def main():
    while True:
        print("\n==============================")
        print("     NUMBER GUESSING GAME")
        print("==============================")

        play_game()

        again = input("\nPlay again? (Y/N): ").upper()

        if again != "Y":
            print("Thanks for playing!")
            break


main()