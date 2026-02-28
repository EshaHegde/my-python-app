"""
app.py - A simple command-line application built with Python.
Includes a number guessing game, fun facts, and graceful input handling.
"""

import random

# --- Fun Facts ---
FUN_FACTS = [
    "Honey never spoils. Archaeologists found 3,000-year-old honey in Egyptian tombs — still edible!",
    "A group of flamingos is called a 'flamboyance.'",
    "Bananas are berries, but strawberries are not — botanically speaking.",
    "Octopuses have three hearts and blue blood.",
    "The Eiffel Tower can grow up to 6 inches taller in summer due to heat expanding the iron.",
    "A day on Venus is longer than a year on Venus.",
    "Cleopatra lived closer in time to the Moon landing than to the building of the Great Pyramid.",
]


def print_welcome():
    """Print a welcome banner when the app starts."""
    print("\n" + "=" * 45)
    print("   Welcome to My First AI-Built App!   ")
    print("=" * 45)


def get_user_name():
    """Ask the user for their name and return it."""
    while True:
        name = input("\nWhat's your name? ").strip()
        if name:  # Make sure they actually typed something
            return name
        print("Please enter a name to continue.")


def print_menu():
    """Display the main menu options."""
    print("\n--- Main Menu ---")
    print("1. Play the Number Guessing Game")
    print("2. View a Fun Fact")
    print("3. Quit")


def play_guessing_game():
    """
    Number guessing game: the computer picks a random number between 1 and 10,
    and the player tries to guess it. They get unlimited attempts.
    """
    secret = random.randint(1, 10)
    print("\n🎲 I'm thinking of a number between 1 and 10. Can you guess it?")

    while True:
        guess_input = input("Your guess: ").strip()

        # Validate that the input is actually a number
        if not guess_input.isdigit():
            print("Please enter a whole number between 1 and 10.")
            continue

        guess = int(guess_input)

        if guess < 1 or guess > 10:
            print("That's out of range! Try a number between 1 and 10.")
        elif guess < secret:
            print("Too low! Guess higher.")
        elif guess > secret:
            print("Too high! Guess lower.")
        else:
            print(f"🎉 Correct! The number was {secret}. Nice work!")
            break  # Exit the loop once they've guessed correctly


def show_fun_fact():
    """Pick and display a random fun fact from the list."""
    fact = random.choice(FUN_FACTS)
    print(f"\n💡 Fun Fact: {fact}")


def main():
    """Main function — runs the app loop until the user chooses to quit."""
    print_welcome()

    # Greet the user by name
    name = get_user_name()
    print(f"\nHey, {name}! Great to have you here. 👋")

    # Keep showing the menu until the user quits
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            play_guessing_game()
        elif choice == "2":
            show_fun_fact()
        elif choice == "3":
            print(f"\nThanks for visiting, {name}! See you next time. 👋\n")
            break  # Exit the loop and end the program
        else:
            # Handle anything that isn't 1, 2, or 3
            print("Invalid choice. Please enter 1, 2, or 3.")


# Entry point — only runs when the script is executed directly
if __name__ == "__main__":
    main()

