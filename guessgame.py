import random

value = random.randint(1, 10)
name = input("Enter your name: ")
num = int(input("Guess a number between 1-10: "))

if num == value:
    print(f"Congratulations {name}! \n You guessed the correct number {value}.")
elif num < value:
    print(f"Sorry {name}, your guess is too low. The correct number was {value}.")
else:
    print(f"Sorry {name}, your guess is too high. The correct number was {value}.")
