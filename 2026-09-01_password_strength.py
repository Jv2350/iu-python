# wrtie a python function to check wheather the given password is strong, medium or weak by assinging score values


def password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    else:
        return "Weak"

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
    if any(char in special_characters for char in password):
        score += 1

    if score >= 4:
        return "Strong"
    elif score == 3:
        return "Medium"
    else:
        return "Weak"


password = input("Enter your password: ")
score = password_strength(password)

print(f"Your password score is {score}")
