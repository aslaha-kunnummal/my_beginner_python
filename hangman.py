import random

WORDS = ["python", "puzzle", "garden", "rocket", "violin"]
MAX_WRONG = 6


def show_state(word, guessed, wrong_count):
    """Print the masked word, wrong guesses left, and letters guessed so far."""
    display = [letter if letter in guessed else "_" for letter in word]
    print("\nWord: " + " ".join(display))
    print(f"Wrong guesses left: {MAX_WRONG - wrong_count}")
    print("Guessed letters: " + (", ".join(sorted(guessed)) if guessed else "none"))


def play():
    word = random.choice(WORDS)
    guessed = []
    wrong_count = 0

    print("=== HANGMAN ===")
    print(f"Guess the {len(word)}-letter word, one letter at a time.")

    while wrong_count < MAX_WRONG:
        show_state(word, guessed, wrong_count)

        # Win check: every letter in the word has been guessed
        if all(letter in guessed for letter in word):
            print(f"\nYou won! The word was '{word}'.")
            return

        guess = input("Enter a letter: ").strip().lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed:
            print("You already guessed that letter.")
        else:
            guessed.append(guess)
            if guess in word:
                print("Correct!")
            else:
                wrong_count += 1
                print("Wrong!")

    # Loop ended because the player ran out of guesses
    print(f"\nGame over! The word was '{word}'.")


if __name__ == "__main__":
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
