# wrtie a python function to check wheather the given password is strong, medium or weak by assinging score values

def calculate_score(password):
    score = 0

    if len(password) >  8:
        score += 2

    elif len (password) >= 6:
        score += 1

        if any(char.isupper() for char in password):
            score += 2
        if any(char.islower() for char in password):
            score += 2
        if any(char.isdigit() for char in password):
            score += 2
        if any(char.isalnum() for char in password):
            score += 2
    return score

def classify_password(score):
    if score >= 4:
        return "Weak"  
    elif score >= 7:
        return "Medium"
    else:
        return "Strong"


password = input("Enter the password: ")
score = calculate_score(password)
strength = classify_password(score)

print(f"Security score of password: '{password}' is {score}")
print(f"Password strength of passowrd: '{password}' is {strength}")

