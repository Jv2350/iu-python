# Password strength checker


def calculate_password_score(password):

    score = 0

    # Check password length
    if len(password) >= 8:
        score += 2

    if len(password) >= 12:
        score += 1

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1

    # Check lowercase letters
    if any(char.islower() for char in password):
        score += 1

    # Check digits
    if any(char.isdigit() for char in password):
        score += 1

    # Check special characters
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


# Main program

password = input("Enter your password: ")

score = calculate_password_score(password)

strength = classify_password(score)

print("\nPassword Security Report")
print("------------------------")
print("Password Score:", score, "/ 7")
print("Password Strength:", strength)
