
import random

words = [
    "python", "computer", "science",
    "programming", "keyboard",
    "education", "technology", "database"
]

hangman_art = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]


def display_word(secret_word, guessed_letters):
    result = ""

    for letter in secret_word:
        if letter in guessed_letters:
            result += letter.upper() + " "
        else:
            result += "_ "

    return result


def play_game():

    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_letters = set()
    max_attempts = 6

    print("\n===== HANGMAN GAME =====")
    print("Guess the hidden word!")

    while len(wrong_letters) < max_attempts:

        print(hangman_art[len(wrong_letters)])

        print("Word:",
              display_word(secret_word, guessed_letters))

        print("Guessed letters:",
              sorted(guessed_letters | wrong_letters))

        print("Remaining attempts:",
              max_attempts - len(wrong_letters))

        guess = input("\nEnter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet letter!")
            continue

        if guess in guessed_letters or guess in wrong_letters:
            print("Already guessed! Try another letter.")
            continue

        if guess in secret_word:

            guessed_letters.add(guess)
            print("Correct guess!")

            if all(letter in guessed_letters
                   for letter in secret_word):

                print("\nWord:", secret_word.upper())
                print("Congratulations! YOU WON!")
                return

        else:

            wrong_letters.add(guess)
            print("Wrong guess!")

    print(hangman_art[6])
    print("\nGAME OVER!")
    print("Correct word:", secret_word.upper())


def main():

    while True:

        play_game()

        choice = input(
            "\nDo you want to play again? (yes/no): "
        ).lower().strip()

        if choice != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
