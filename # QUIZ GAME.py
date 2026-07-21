#        QUIZ GAME
# ============================

import json


# Load questions from JSON
def load_questions():
    with open("questions.json", "r") as file:
        return json.load(file)

# Ask questions
def play_quiz(questions):

    score = 0

    print("\n========== QUIZ GAME ==========\n")

    for number, question in enumerate(questions, start=1):

        print(f"{number}. {question['question']}")

        for option in question["options"]:
            print(option)

        answer = input("Your answer (A/B/C/D): ").upper()

        if answer == question["answer"]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(
                f"❌ Wrong! Correct answer: {question['answer']}\n"
            )

    return score


# Show results
def show_result(score, total):

    percentage = (score / total) * 100

    print("========== RESULT ==========")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {percentage:.2f}%")

    if percentage >= 90:
        print("Grade: Excellent 🏆")
    elif percentage >= 70:
        print("Grade: Good ⭐")
    elif percentage >= 50:
        print("Grade: Pass 🙂")
    else:
        print("Grade: Try Again 📚")


# Main program
def main():

    questions = load_questions()

    while True:

        score = play_quiz(questions)

        show_result(score, len(questions))

        again = input("\nPlay again? (Y/N): ").upper()

        if again != "Y":
            print("Thanks for playing!")
            break


main()