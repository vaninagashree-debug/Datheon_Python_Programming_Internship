import random

# Word list
WORDS = [
    "PYTHON", "DATHEON", "PROGRAM", "COMPUTER",
    "DEVELOPER", "HANGMAN", "CODING", "KEYBOARD",
    "ALGORITHM", "SOFTWARE"
]

# Hangman ASCII art stages
HANGMAN_STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =======
    """
]


def display_word(word, guessed_letters):
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in word
    )


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")

    while wrong_guesses < max_attempts:
        print(HANGMAN_STAGES[wrong_guesses])
        print("\nWord:", display_word(secret_word, guessed_letters))
        print("Wrong attempts:", wrong_guesses, "/", max_attempts)

        if guessed_letters:
            print("Guessed letters:", ", ".join(sorted(guessed_letters)))

        guess = input("\nGuess a letter: ").strip().upper()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue

        # Prevent duplicate guesses
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.add(guess)

        # Check guess
        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

        # Check victory
        if all(letter in guessed_letters for letter in secret_word):
            print("\n" + HANGMAN_STAGES[wrong_guesses])
            print("Word:", display_word(secret_word, guessed_letters))
            print("\nCONGRATULATIONS! YOU WON!")
            return

    # Defeat screen
    print(HANGMAN_STAGES[max_attempts])
    print("\nGAME OVER!")
    print("The word was:", secret_word)


def main():
    play_game()


if __name__ == "__main__":
    main()