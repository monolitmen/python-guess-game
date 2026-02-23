import random

print("Guess the number game (1 to 5)")
print("You have 3 attempts.Good luck!🍀\n")

secret_number = random.randint(1, 5)
attempts = 3

for attempt in range(1, attempts + 1):
    try:
        guess = input(f"Attempt {attempt}/{attempts}: ").strip()
        guess = int(guess)

        if guess == secret_number:
            print(f"You guessed it in {attempt} attempt(s)!Great job!🎉")
            break
        else:
            print("Wrong guess.")
            if attempt < attempts:
                print("Try again!\n")
            else:
                print(f"Game over. The secret number was: {secret_number}")
    except ValueError:
        print("Please enter a number only! Attempt doesn't count.\n")

input("\nPress Enter to exit...")
