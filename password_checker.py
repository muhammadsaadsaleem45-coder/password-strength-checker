"""Password Strength Checker: a beginner cybersecurity project."""
import getpass

COMMON = {"password", "123456", "12345678", "qwerty", "abc123",
          "password123", "admin", "iloveyou", "pakistan", "111111"}


def check_password(password):
    """Return (rating, list of tips) for a password."""
    if password.lower() in COMMON:
        return "Very Weak", ["This is a very common password. Choose another."]

    checks = [
        (len(password) >= 12, "Use at least 12 characters."),
        (any(c.islower() for c in password), "Add a lowercase letter."),
        (any(c.isupper() for c in password), "Add an uppercase letter."),
        (any(c.isdigit() for c in password), "Add a number."),
        (any(not c.isalnum() for c in password), "Add a symbol."),
    ]
    tips = [tip for passed, tip in checks if not passed]
    score = len(checks) - len(tips)

    if len(password) < 8 or score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Medium"
    else:
        rating = "Strong"
    return rating, tips


def main():
    password = getpass.getpass("Enter a password (hidden): ")
    rating, tips = check_password(password)
    print(f"Strength: {rating}")
    for tip in tips:
        print(f"- {tip}")


if __name__ == "__main__":
    main()
