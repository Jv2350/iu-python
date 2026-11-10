# Password security score calculator


def calculate_password_score(password):

    score = 0

    # Password length
    if len(password) >= 8:
        score += 2

    if len(password) >= 12:
        score += 1

    # Uppercase letters
    if any(char.isupper() for char in password):
        score += 1

    # Lowercase letters
    if any(char.islower() for char in password):
        score += 1

    # Digits
    if any(char.isdigit() for char in password):
        score += 1

    # Special characters
    if any(not char.isalnum() for char in password):
        score += 1

    return score


def classify_password(score):

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    else:
        return "Strong"


password = input("Enter your password: ")

score = calculate_password_score(password)

strength = classify_password(score)

print("\nPassword Security Report")
print("------------------------")
print("Total Score:", score, "/ 7")
print("Password Strength:", strength)
