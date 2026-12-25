"""Rate password strength and give feedback."""
import re


def score_password(pw):
    checks = {
        "at least 8 characters": len(pw) >= 8,
        "a lowercase letter": bool(re.search(r"[a-z]", pw)),
        "an uppercase letter": bool(re.search(r"[A-Z]", pw)),
        "a digit": bool(re.search(r"\d", pw)),
        "a symbol": bool(re.search(r"[^A-Za-z0-9]", pw)),
    }
    score = sum(checks.values())
    missing = [name for name, ok in checks.items() if not ok]
    labels = ["very weak", "weak", "fair", "good", "strong", "very strong"]
    return score, labels[score], missing


if __name__ == "__main__":
    pw = input("Enter a password to test: ")
    score, label, missing = score_password(pw)
    print(f"Strength: {label} ({score}/5)")
    if missing:
        print("Add: " + ", ".join(missing))
