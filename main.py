import random

print("Welcome to the Number Guessing Game!")

number = random.randint(1, 100)
attempts = 0

while True:
    guess = input("Guess a number between 1 and 100: ")

    if not guess.isdigit():
        print("Please enter a valid number.")
        continue

    guess = int(guess)
    attempts += 1

    if guess == number:
        print(f"Congratulations! You guessed it! Number of attempts: {attempts}")
        break
    elif guess < number:
        print("Try a bigger number.")
    else:
        print("Try a smaller number.")
