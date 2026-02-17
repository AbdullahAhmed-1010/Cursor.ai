import random

def number_guessing_game():
    """A simple number guessing game."""
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess it?\n")
    
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    
    while attempts < max_attempts:
        try:
            # Get user's guess
            guess = int(input(f"Enter your guess (attempt {attempts + 1}/{max_attempts}): "))
            attempts += 1
            
            # Check the guess
            if guess < secret_number:
                print("Too low! Try again.\n")
            elif guess > secret_number:
                print("Too high! Try again.\n")
            else:
                print(f"\n🎉 Congratulations! You guessed it in {attempts} attempt(s)!")
                print(f"The number was {secret_number}.")
                return True
                
        except ValueError:
            print("Please enter a valid number.\n")
            attempts -= 1  # Don't count invalid input as an attempt
    
    # If we get here, the user ran out of attempts
    print(f"\n😔 Game Over! You ran out of attempts.")
    print(f"The number was {secret_number}.")
    return False

def main():
    """Main game loop."""
    while True:
        number_guessing_game()
        
        # Ask if user wants to play again
        play_again = input("\nWould you like to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing! Goodbye!")
            break
        print()

if __name__ == "__main__":
    main()
