import random

def number_guessing_game():
    print(" Welcome to the Number Guessing Game!")

    lower = int(input("Enter the lower bound of the range: "))
    upper = int(input("Enter the upper bound of the range: "))

    secret_number = random.randint(lower, upper)
    attempts = 0

    print(f"\nI have picked a number between {lower} and {upper}. Can you guess it?")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low!  Try again.")
        elif guess > secret_number:
            print("Too high!  Try again.")
        else:
            print(f" Congratulations! You guessed the number {secret_number} in {attempts} attempts.")
            break

number_guessing_game()
