import random
import string

# Function to check password strength
def password_strength(password):

    score = 0

    # Length check
    if len(password) >= 8:
        score += 1

    # Lowercase check
    if any(char.islower() for char in password):
        score += 1

    # Uppercase check
    if any(char.isupper() for char in password):
        score += 1

    # Digit check
    if any(char.isdigit() for char in password):
        score += 1

    # Special character check
    if any(char in string.punctuation for char in password):
        score += 1

    # Strength Result
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


# Function to suggest strong password
def generate_password():

    chars = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(chars) for i in range(12))

    return password


# Main Program
user_password = input("Enter Password: ")

strength = password_strength(user_password)

print("Password Strength:", strength)

if strength != "Strong":
    print("Suggested Password:", generate_password())
