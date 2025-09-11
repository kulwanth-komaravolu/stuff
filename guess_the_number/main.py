import random
import os


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def main():
    points = 0
    play_again = "yes"

    while play_again.lower() in ("yes", "y"):
        clear_screen()
        print("   Guess the Number!   ")
        print("---------------------------------")
        print(f"Current Points: {points}\n")

        secret_number = random.randint(1, 100)
        guess_count = 0
        guess = None
        print("I've picked a number between 1 and 100.")
        while guess != secret_number:
            try:
                guess = int(input("Enter your guess: "))
                guess_count += 1
                if guess < 1 or guess > 100:
                    print("Please guess a number between 1 and 100.")
                elif guess < secret_number:
                    print("Too low! Try again.")
                elif guess > secret_number:
                    print("Too high! Try again.")
                else:
                    # Correct guess, break the guessing loop
                    print(f"\nCongratulations! You guessed the number {secret_number} in {guess_count} attempts!")
                    score_for_round = max(0, 100 - (guess_count - 1) * 5)
                    points += score_for_round
                    print(f"You earned {score_for_round} points for this round.")
                    print(f"Total Points: {points}")
                    break
            except ValueError:
                print("That's not a valid number. Please try again.")

        play_again = input("\nDo you want to play again? (yes/no): ")

    clear_screen()
    print("---------------------------------")
    print("   Final Score   ")
    print("---------------------------------")
    print(f"Your final score is: {points}")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
