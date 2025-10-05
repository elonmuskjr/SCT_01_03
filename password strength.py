import re

def assess_password_strength(password: str) -> dict:
    """
    Assess the strength of a given password based on length, 
    uppercase/lowercase usage, digits, and special characters.
    """

    length = len(password)
    has_upper = bool(re.search(r'[A-Z]', password))
    has_lower = bool(re.search(r'[a-z]', password))
    has_digit = bool(re.search(r'\d', password))
    has_special = bool(re.search(r'[@$!%*?&^#_\-+=<>.,;:]', password))

    score = sum([has_upper, has_lower, has_digit, has_special])
    if length >= 12:
        score += 1
    elif length < 8:
        score -= 1


    if score <= 1:
        strength = "Weak"
    elif score == 2:
        strength = "Moderate"
    elif score == 3:
        strength = "Strong"
    else:
        strength = "Very Strong"


    suggestions = []
    if length < 12:
        suggestions.append("Use at least 12 characters.")
    if not has_upper:
        suggestions.append("Add uppercase letters (A-Z).")
    if not has_lower:
        suggestions.append("Add lowercase letters (a-z).")
    if not has_digit:
        suggestions.append("Include numbers (0-9).")
    if not has_special:
        suggestions.append("Include special characters (e.g. !, @, #, $).")

    return {
        "password": password,
        "length": length,
        "strength": strength,
        "score": score,
        "criteria": {
            "uppercase": has_upper,
            "lowercase": has_lower,
            "digits": has_digit,
            "special_chars": has_special
        },
        "suggestions": suggestions
    }

if __name__ == "__main__":
    pwd = input("Enter your password: ")
    result = assess_password_strength(pwd)
    print("\nPassword Strength Report:")
    for k, v in result.items():
        print(f"{k}: {v}")
