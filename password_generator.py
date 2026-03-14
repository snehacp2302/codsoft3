import random
import string

LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{}|;:,.<>?"


def generate_password(length, use_upper, use_digits, use_symbols):
    pool = LOWERCASE
    guaranteed = [random.choice(LOWERCASE)]

    if use_upper:
        pool += UPPERCASE
        guaranteed.append(random.choice(UPPERCASE))
    if use_digits:
        pool += DIGITS
        guaranteed.append(random.choice(DIGITS))
    if use_symbols:
        pool += SYMBOLS
        guaranteed.append(random.choice(SYMBOLS))

    remaining = [random.choice(pool) for _ in range(length - len(guaranteed))]
    password_list = guaranteed + remaining
    random.shuffle(password_list)
    return "".join(password_list)


def strength_label(length, use_upper, use_digits, use_symbols):
    score = sum([length >= 12, length >= 16, use_upper, use_digits, use_symbols])
    if score <= 2:
        return "Weak"
    elif score <= 3:
        return "Medium"
    elif score == 4:
        return "Strong"
    else:
        return "Very Strong"


def get_yes_no(prompt):
    while True:
        ans = input(prompt + " (y/n): ").strip().lower()
        if ans in ("y", "yes"):
            return True
        elif ans in ("n", "no"):
            return False
        print("Please enter y or n.")


def get_int(prompt, min_val, max_val):
    while True:
        try:
            val = int(input(prompt))
            if min_val <= val <= max_val:
                return val
            print(f"Enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def main():
    print("\n====== PASSWORD GENERATOR ======")
    history = []

    while True:
        print("\n1. Generate password")
        print("2. View history")
        print("3. Quit")

        choice = input("\nChoose (1-3): ").strip()

        if choice == "1":
            length      = get_int("Length (8-64): ", 8, 64)
            use_upper   = get_yes_no("Include uppercase?")
            use_digits  = get_yes_no("Include digits?")
            use_symbols = get_yes_no("Include symbols?")
            how_many    = get_int("How many to generate (1-10)? ", 1, 10)

            print("\n--- Generated Passwords ---")
            for i in range(how_many):
                pwd = generate_password(length, use_upper, use_digits, use_symbols)
                strength = strength_label(length, use_upper, use_digits, use_symbols)
                print(f"{i+1}. {pwd}  [{strength}]")
                history.append(pwd)

        
        elif choice == "2":
            if not history:
                print("No passwords generated yet.")
            else:
                print(f"\n--- history ({len(history)} passwords) ---")
                for i,p in enumerate(history,1):
                    print(f"{i:>2}.{p}")

        elif choice =="3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. pick 1,2, or 3.")


if __name__ == "__main__":
    main()
    

