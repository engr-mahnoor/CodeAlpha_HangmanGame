import random

# List of predefined words
words = ["python", "apple", "computer", "banana", "school"]

# Randomly select a word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
attempts = 6

print("=" * 40)
print("       WELCOME TO HANGMAN GAME")
print("=" * 40)

while attempts > 0:

    # Display the current progress
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if the word is fully guessed
    if "_" not in display:
        print("\n Congratulations! You guessed the word:", secret_word)
        break

    print("Attempts Left:", attempts)

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check if letter already guessed
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct Guess!")
    else:
        attempts -= 1
        print("Wrong Guess!")

# If player loses
if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", secret_word)