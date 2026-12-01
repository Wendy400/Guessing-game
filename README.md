# Number Guessing Game 🎯

## Description
A simple command-line number guessing game built using Python.

The program generates a random number between 1 and 10 and asks the player to guess the number. It then compares the player's guess with the randomly generated number and provides feedback on whether the guess is correct, too low, or too high.

## Features
- Generates a random number between 1 and 10.
- Collects the player's name.
- Accepts the player's number guess.
- Checks whether the guess is correct.
- Provides feedback if the guess is too high or too low.
- Displays the correct number if the player guesses incorrectly.

## Technologies Used
- Python 3
- Random Module
- Variables
- User Input (`input()`)
- Conditional Statements (`if`, `elif`, `else`)
- Comparison Operators
- Formatted Strings (f-strings)

## How to Run the Program

1. Clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python number_guessing.py #this is in windows , in linux use python3 in place for python
```

5. Enter your name and guess a number between 1 and 10.

## Example

```text
Enter your name: Wendy
Guess a number between 1-10: 5

Sorry Wendy, your guess is too low.
The correct number was 8.
```

## Learning Objectives
This project demonstrates basic Python programming concepts, including:
- Importing and using Python modules.
- Generating random numbers using `random.randint()`.
- Collecting and converting user input.
- Comparing numerical values.
- Using conditional statements to make decisions.
- Displaying formatted output using f-strings.

## Future Improvements
- Allow the player to make multiple guesses.
- Give the player a limited number of attempts.
- Add a scoring system.
- Validate user input to ensure guesses are between 1 and 10.
- Allow the player to restart the game.

