"""Password generator: core logic plus a console version."""
import random
import string

# SystemRandom is part of the random module and is safe for passwords
rng = random.SystemRandom()
GROUPS = [string.ascii_uppercase, string.ascii_lowercase, string.digits, string.punctuation]
ALL_CHARS = "".join(GROUPS)
MIN_LENGTH, MAX_LENGTH = 4, 64


def generate_password(length):
    """Return a random password with at least one character of each type."""
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(f"Length must be between {MIN_LENGTH} and {MAX_LENGTH}.")
    password = [rng.choice(group) for group in GROUPS]  # one of each
    for _ in range(length - len(GROUPS)):               # fill the rest
        password.append(rng.choice(ALL_CHARS))
    rng.shuffle(password)                               # hide the pattern
    return "".join(password)


def main():
    while True:
        try:
            length = int(input("Enter password length (4-64): "))
            print("Your password:", generate_password(length))
        except ValueError:
            print("Please enter a whole number from 4 to 64.")
            continue
        if input("Generate another? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()
