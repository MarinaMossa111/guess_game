import random  # Import the random module to generate random numbers


def start_game_message():
    """Display a welcome message to set the context for the player."""
    print("THIS IS NUMBER GUESSING GAME. START YOUR GAME NOW!")


def generate_secret_number():
    """Generate a random integer between 0 and 100 as the secret number for the game.

    Returns:
        int: A random number between 0 and 100 (inclusive)
    """
    return random.randint(0, 100)  # Using randint for inclusive range


def guess_game():
    """Main game logic that handles the guessing mechanism, attempts tracking, and user feedback.

    Returns:
        bool: True if player wants to play again, False otherwise
    """
    # Generate the secret number that player needs to guess
    secret_number = generate_secret_number()

    # Game configuration - maximum allowed attempts
    max_attempts = 5
    attempts = 0  # Track current number of attempts

    # Main game loop - continues until player uses all attempts
    while attempts < max_attempts:
        # Calculate and display remaining attempts to keep player informed
        remaining_attempts = max_attempts - attempts
        print(f"You have {remaining_attempts} attempts left!")

        try:
            # Get player's guess with attempt counter in prompt for better UX
            guess_num = int(
                input(
                    f"Enter your guess (0-100), attempt : {attempts+1} / {max_attempts} : "
                )
            )
        except ValueError:
            # Handle non-integer input gracefully without counting as an attempt
            print("Invalid input. Please enter a valid number between 0 and 100")
            continue  # Skip the rest of the loop and try again

        # Increment attempt counter only after valid input
        attempts += 1

        # Provide feedback to guide player toward the correct number
        if guess_num > secret_number:
            print("The number is smaller than your guess.")  # Hint: too high
        elif guess_num < secret_number:
            print("The number is bigger than your guess.")  # Hint: too low
        else:
            # Winning condition - correct guess
            print(f"Congratulations! The number was {secret_number} :)")
            print("You Won!")
            break  # Exit the loop immediately after winning

    else:
        # This block executes only if while loop completes normally (no break)
        # Player lost - reveal the secret number
        print(
            "You have exceeded the maximum number of attempts. The number was:",
            secret_number,
        )

    # Post-game option - ask if player wants to continue
    play_again = input("Do you want another round? (y/n): ").lower()
    if play_again == "y":
        return True  # Signal to continue playing
    else:
        print("Thanks for playing! See you next time :)")
        return False  # Signal to end game


# Main game execution loop
while True:
    if not guess_game():  # Run game and check return value
        break  # Exit the loop if player doesn't want to continue
