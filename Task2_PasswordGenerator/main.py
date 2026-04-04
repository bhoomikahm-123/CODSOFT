import random
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    characters = ""

    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if characters == "":
        return "Error: No character types selected!"

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def check_strength(password):
    length = len(password)

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    score = sum([has_upper, has_lower, has_digit, has_symbol])

    if length >= 12 and score >= 3:
        return "Strong "
    elif length >= 8 and score >= 2:
        return "Medium "
    else:
        return "Weak "


def main():
    print("PASSWORD GENERATOR")

    try:
        length = int(input("Enter password length: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    print("\nSelect character types:")
    use_upper = input("Include UPPERCASE letters? (y/n): ").lower() == 'y'
    use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
    use_digits = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)

    if "Error" in password:
        print(password)
    else:
        print("\nGenerated Password:", password)
        print("Password Strength:", check_strength(password))


if __name__ == "__main__":
    main()