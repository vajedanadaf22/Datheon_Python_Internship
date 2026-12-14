import random

# Words for the game
words = ["python", "computer", "programming", "developer", "keyboard"]

# Hangman stages
hangman = [
    """
     -----
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

def play_game():
    secret_word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_attempts = 6

    print("Welcome to Hangman Game!")

    while wrong_guesses < max_attempts:
        print(hangman[wrong_guesses])

        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Guessed letters:", guessed_letters)
        print("Attempts left:", max_attempts - wrong_guesses)

        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You won!")
            return

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess not in secret_word:
            wrong_guesses += 1
            print("Wrong guess!")
        else:
            print("Correct guess!")

    print(hangman[wrong_guesses])
    print("You lost! The word was:", secret_word)


play_game()