import re

def check_password_strength(password: str) -> str:
    """
    Evaluates the strength of a given password based on five criteria:
    1. Contains at least one number
    2. Contains an uppercase letter
    3. Contains a lowercase letter
    4. Has a minimum length of 8 characters
    5. Contains at least one special character
    """
    
    # Criteria checks
    contains_number = any(ch.isdigit() for ch in password)
    contains_upper = any(ch.isupper() for ch in password)
    contains_lower = any(ch.islower() for ch in password)
    long_enough = len(password) >= 8
    contains_special = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

    # Count how many conditions are satisfied
    criteria_count = sum([contains_number, contains_upper, contains_lower, long_enough, contains_special])

    # Strength classification
    strength_levels = {
        5: "Very Strong (all criteria met).",
        4: "Strong (4 out of 5 criteria met).",
        3: "Moderate (3 out of 5 criteria met)."
    }
    return f"Password Strength Level: {strength_levels.get(criteria_count, 'Weak (less than 3 criteria met).')}"

def display_tips() -> None:
    """Prints password security best practices."""
    print("\n---------------- Password Security Tips -----------------")
    tips = [
        "1. Aim for at least 12 characters.",
        "2. Mix uppercase, lowercase, numbers, and symbols.",
        "3. Avoid common or dictionary words.",
        "4. Don't use personal details (like birthdays or names).",  # ✅ fixed here
        "5. Use passphrases (combine multiple random words).",
        "6. Never reuse passwords across accounts.",
        "7. Change passwords periodically.",
        "8. Enable Two-Factor Authentication (2FA).",
        "9. Avoid typing passwords on suspicious websites.",
        "10. Consider using a password manager."
    ]
    for tip in tips:
        print(tip)

def main():
    print("\n---------------- Password Strength Checker -----------------")
    display_tips()

    # Prompt user for password
    password = input("\nEnter your password: ")

    # Mask for display
    if len(password) > 2:
        masked = password[0] + "#" * (len(password) - 2) + password[-1]
    else:
        masked = password

    # Show results
    print(f"\nEntered Password: {masked}")
    print(check_password_strength(password))

if __name__ == "__main__":
    main()
