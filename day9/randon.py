'''
23. Number Guessing Prep: Write a program that generates a random number between 1 and 10 (use
import random and random.randint(1, 10) ), then asks the user to guess it. Display whether they got
it right or wrong.
'''
import random

# Generate a random number between 1 and 10
secret_number = random.randint(1, 10)

# Ask user for their guess
guess = int(input("Guess a number between 1 and 10: "))

# Check if the guess is correct
if guess == secret_number:
    print("🎉 Correct! You guessed it!")
else:
    print(f"❌ Wrong! The correct number was {secret_number}.")


