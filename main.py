import random
import string
import time

# ==========================
# COLORS
# ==========================

CYAN = "\033[96m"
MAGENTA = "\033[95m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
WHITE = "\033[97m"
RESET = "\033[0m"

# ==========================
# ASCII ART
# ==========================

print(MAGENTA + r"""

██████╗  █████╗ ███████╗███████╗██╗    ██╗ ██████╗ ██████╗ ██████╗
██╔══██╗██╔══██╗██╔════╝██╔════╝██║    ██║██╔═══██╗██╔══██╗██╔══██╗
██████╔╝███████║███████╗███████╗██║ █╗ ██║██║   ██║██████╔╝██║  ██║
██╔═══╝ ██╔══██║╚════██║╚════██║██║███╗██║██║   ██║██╔══██╗██║  ██║
██║     ██║  ██║███████║███████║╚███╔███╔╝╚██████╔╝██║  ██║██████╔╝
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝

 ██████╗ ███████╗███╗   ██╗███████╗██████╗  █████╗ ████████╗ ██████╗ ██████╗
██╔════╝ ██╔════╝████╗  ██║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔══██╗
██║  ███╗█████╗  ██╔██╗ ██║█████╗  ██████╔╝███████║   ██║   ██║   ██║██████╔╝
██║   ██║██╔══╝  ██║╚██╗██║██╔══╝  ██╔══██╗██╔══██║   ██║   ██║   ██║██╔══██╗
╚██████╔╝███████╗██║ ╚████║███████╗██║  ██║██║  ██║   ██║   ╚██████╔╝██║  ██║
 ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝

""" + RESET)

print(CYAN + "⚡ CYBER SECURITY PASSWORD SYSTEM v2.0 ⚡\n" + RESET)

# ==========================
# LOADING ANIMATION
# ==========================

print(YELLOW + "Initializing secure generator", end="" + RESET)

for _ in range(6):
    time.sleep(0.3)
    print(".", end="", flush=True)

print(GREEN + "\nSYSTEM ONLINE ✓\n" + RESET)

history = []

# ==========================
# PASSWORD GENERATOR
# ==========================

def generate_password(length):

    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    symbol = random.choice("!@#$%^&*()_+-=[]{}<>?")

    remaining = length - 4

    all_chars = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*()_+-=[]{}<>?"
    )

    password = [upper, lower, digit, symbol]

    for _ in range(remaining):
        password.append(random.choice(all_chars))

    random.shuffle(password)

    return "".join(password)

# ==========================
# STRENGTH CHECKER
# ==========================

def strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if len(password) >= 16:
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c in "!@#$%^&*()_+-=[]{}<>?" for c in password):
        score += 1

    if score <= 2:
        return RED + "██░░░░░░░░  WEAK 🔴" + RESET

    elif score <= 4:
        return YELLOW + "██████░░░░  MEDIUM 🟡" + RESET

    elif score <= 5:
        return GREEN + "████████░░  STRONG 🟢" + RESET

    else:
        return CYAN + "██████████  ELITE 🔥" + RESET

# ==========================
# MAIN PROGRAM
# ==========================

while True:

    try:

        print(BLUE + "═" * 60 + RESET)

        length = int(input("🔐 Password Length (minimum 4): "))

        if length < 4:
            print(RED + "Length must be at least 4!\n" + RESET)
            continue

        amount = int(input("📦 Number of Passwords: "))

        print()

        for i in range(amount):

            password = generate_password(length)

            history.append(password)

            print(
                GREEN +
                f"PASSWORD #{i+1}"
                + RESET
            )

            print(WHITE + password + RESET)

            print("Strength:", strength(password))

            print()

        print(CYAN + "═" * 60 + RESET)

        choice = input(
            "\nView password history? (y/n): "
        ).lower()

        if choice == "y":

            print(MAGENTA + "\nPASSWORD HISTORY\n" + RESET)

            for number, item in enumerate(history, start=1):
                print(f"{number}. {item}")

        again = input(
            "\nGenerate more passwords? (y/n): "
        ).lower()

        if again != "y":

            print(
                GREEN +
                "\n✓ Session Ended Securely"
                + RESET
            )

            print(
                CYAN +
                "Thank you for using PASSWORD GENERATOR"
                + RESET
            )

            break

    except ValueError:
        print(
            RED +
            "\nPlease enter valid numbers!\n"
            + RESET
        )
