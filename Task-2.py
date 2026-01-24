import random
import string


def get_valid_length():
# Validate password length input.
    while True:
        try:
            length = int(input("Enter password length (4-50): "))
            if 4 <= length <= 50:
                return length
            else:
                print("⚠ Length must be between 4 and 50.")
        except ValueError:
            print("⚠ Please enter a valid integer.")


def get_character_set():
# Build character set based on user preferences.
    charset = ""

    use_letters = input("Include letters? (y/n): ").strip().lower()
    if use_letters == "y":
        charset += string.ascii_letters

    use_numbers = input("Include numbers? (y/n): ").strip().lower()
    if use_numbers == "y":
        charset += string.digits

    use_symbols = input("Include symbols? (y/n): ").strip().lower()
    if use_symbols == "y":
        charset += string.punctuation

    if not charset:
        print("⚠ You must select at least one character type.")
        return get_character_set()

    return charset


def generate_password(length, charset):
# Generate a random password.
    return "".join(random.choice(charset) for _ in range(length))


def main():
    print("=== Password Generator ===")

    length = get_valid_length()
    charset = get_character_set()

    password = generate_password(length, charset)

    print("\n--- Generated Password ---")
    print(password)


if __name__ == "__main__":
    main()
