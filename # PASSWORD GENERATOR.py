#      PASSWORD GENERATOR



import random
import string

def generate_password(length, upper, lower, digits, symbols):
    characters = ""

    if upper:
        characters += string.ascii_uppercase
    if lower:
        characters += string.ascii_lowercase
    if digits:
        characters += string.digits
    if symbols:
        characters += string.punctuation

    if characters == "":
        return None

    password = ""
    for i in range(length):
        password += random.choice(characters)

    return password


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def main():
    print("==============================")
    print("     PASSWORD GENERATOR")
    print("==============================")

    length = int(input("Password length: "))

    upper = input("Include uppercase? (y/n): ").lower() == "y"
    lower = input("Include lowercase? (y/n): ").lower() == "y"
    digits = input("Include numbers? (y/n): ").lower() == "y"
    symbols = input("Include symbols? (y/n): ").lower() == "y"

    password = generate_password(length, upper, lower, digits, symbols)

    if password:
        print("\nGenerated Password:", password)
        print("Strength:", check_strength(password))
    else:
        print("You must select at least one character type.")

main()