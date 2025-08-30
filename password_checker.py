import re

def check_strength(password):
    """
    Checks the strength of the password and provides its strength and feedback.
    """
    score = 0
    feedback = []

    # Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("[*] Password must be atleast 8 characters long!")

    # Case
    if re.search(r'[a-z]', password) and re.search(r'[A-Z]', password):
        score += 1
    elif re.search(r'[a-z]', password):
        feedback.append('[*] Add upper case characters.')
    elif re.search(r'[A-Z]', password):
        feedback.append('[*] Add lower case characters.')
    else:
        feedback.append('[*] Add both lower case and upper case characters.')

    # number
    if re.search(r'[\d]', password):
        score += 1
    else:
        feedback.append('[*] Add numbers.')

    # Special Characters
    if re.search(r'[`!@#$%^&*()_+\-=\[\]{};:\'",.<>/?`~|]', password):
        score += 1
    else:
        feedback.append('[*] Add Special characters (e.g., !@#$).')

    # Strength Check
    if score == 4:
        strength = "Very Strong"
        final_message = "Your password is very strong!"
    elif score == 3:
        strength = "Strong"
        final_message = "Your password is strong. You could make it stronger by adding more variety."
    elif score == 2:
        strength = "Moderate"
        final_message = "Your password is a bit weak. Try to add more complexity."
    else:
        strength = "Weak"
        final_message = "Your password is weak. A strong password should have a mix of all character types."
    
    return strength, final_message, feedback

password = input("[!] Enter your password: ")
strength, message, feedback = check_strength(password)

print(f"\nPassword strength: {strength}")
print(f"Feedback: {message}")
if feedback:
    print("Suggestions:")
    for suggestion in feedback:
        print(f"- {suggestion}")
