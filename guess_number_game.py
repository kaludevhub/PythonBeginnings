import random

def play_game():
    print("\n🎯 Welcome to Kalu's Guessing Game!")

    # Difficulty selection
    while True:
        print("\nChoose difficulty:")
        print("1. Easy (1–10)")
        print("2. Intermediate (1–100)")
        print("3. Hard (1–1000)")
        print("Q. Quit")

        difficulty = input("Enter choice (1/2/3/Q): ").strip().lower()

        if difficulty == 'q':
            print("Goodbye, Kalu!")
            return

        if difficulty == '1':
            max_range = 10
            break
        elif difficulty == '2':
            max_range = 100
            break
        elif difficulty == '3':
            max_range = 1000
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or Q.")

    secret_number = random.randint(1, max_range)
    lives = 6

    print(f"\nI'm thinking of a number between 1 and {max_range}. You have {lives} lives.")

    while lives > 0:
        guess_input = input("Enter your guess (or Q to quit): ").strip().lower()

        if guess_input == 'q':
            print("You quit the game. The number was", secret_number)
            return

        if not guess_input.isdigit():
            print("❌ Invalid input. Please enter a number.")
            continue

        guess = int(guess_input)

        if guess < 1 or guess > max_range:
            print(f"❌ Out of range! Please guess between 1 and {max_range}.")
            continue

        if guess == secret_number:
            print("🎉 Correct! You guessed it.")
            break
        elif guess < secret_number:
            print("🔼 Too low.")
        else:
            print("🔽 Too high.")

        lives -= 1
        print(f"Lives remaining: {lives}")

        if lives == 0:
            print("💀 Game over. The number was", secret_number)

# Main loop
while True:
    play_game()
    again = input("\nWould you like to play again? (Y/N): ").strip().lower()
    if again != 'y':
        print("Thanks for playing")
        break 
