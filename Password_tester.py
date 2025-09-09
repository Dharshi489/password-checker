import re

def check_password_strength(password):
    # Initialize score and feedback
    score = 0
    feedback = []

    # Check length
    if len(password) >= 12:
        score += 2
        feedback.append("Good: Password is 12+ characters.")
    elif len(password) >= 8:
        score += 1
        feedback.append("Okay: Password is 8+ characters, but 12+ is better.")
    else:
        feedback.append("Weak: Password is too short (<8 characters).")

    # Check for uppercase letters
    if re.search("[A-Z]", password):
        score += 1
        feedback.append("Good: Contains uppercase letters.")
    else:
        feedback.append("Weak: No uppercase letters.")

    # Check for lowercase letters
    if re.search("[a-z]", password):
        score += 1
        feedback.append("Good: Contains lowercase letters.")
    else:
        feedback.append("Weak: No lowercase letters.")

    # Check for numbers
    if re.search("[0-9]", password):
        score += 1
        feedback.append("Good: Contains numbers.")
    else:
        feedback.append("Weak: No numbers.")

    # Check for special characters
    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
        feedback.append("Good: Contains special characters.")
    else:
        feedback.append("Weak: No special characters.")

    # Check for common passwords (simplified example)
    common_passwords = ["password", "123456", "qwerty"]
    if password.lower() in common_passwords:
        score = 0
        feedback.append("Critical: Password is too common!")

    # Provide overall strength
    if score >= 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, feedback

# Test the password
password = input("Enter a password to test: ")
strength, feedback = check_password_strength(password)

print(f"\nPassword Strength: {strength}")
print("Feedback:")
for comment in feedback:
    print(f"- {comment}")