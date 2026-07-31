import random

from words import fruits

MAX_LIVES = 6

def choose_word():
    """Select a random fruit."""
    return random.choice(fruits)


def initialize_game(word):
    """Create the starting game state."""
    lives = MAX_LIVES
    guessed_letters = []
    hidden_word = ["_"] * len(word)

    return lives, guessed_letters, hidden_word


def display_status(hidden_word, lives, guessed_letters):
    """Display the current game status."""

    print("\n" + "=" * 45)
    print("Word :", " ".join(hidden_word))

    print("\nLives :", end=" ")

    print("❤️ " * lives + "🤍 " * (6 - lives))

    if guessed_letters:
        print("\nUsed Letters :", " ".join(sorted(guessed_letters)))

    print("=" * 45)

def get_guess(guessed_letters):
    """Get a valid letter from the player."""

    while True:

        guess = input("\nEnter a letter: ").strip().lower()

        # Check if only one character was entered
        if len(guess) != 1:
            print("❌ Please enter only one letter.")
            continue

        # Check if it is an alphabet
        if not guess.isalpha():
            print("❌ Please enter only alphabets.")
            continue

        # Check for repeated guesses
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        return guess

    
def process_guess(word, guess, hidden_word):
    """Reveal the guessed letter if it exists."""

    if guess in word.lower():

        for index, letter in enumerate(word):

            if letter.lower() == guess:
                hidden_word[index] = letter

        return True

    return False


def check_win(hidden_word):
    """Return True if the player guessed the whole word."""
    return "_" not in hidden_word


def check_loss(lives):
    """Return True if no lives are left."""
    return lives == 0


def start_game():

    word = choose_word()

    lives, guessed_letters, hidden_word = initialize_game(word)

    while True:

        display_status(hidden_word, lives, guessed_letters)

        guess = get_guess(guessed_letters)

        guessed_letters.append(guess)

        if process_guess(word, guess, hidden_word):

            print("\n✅ Correct!")

        else:

            lives -= 1

            print("\n❌ Wrong!")

        if check_win(hidden_word):

            print("\n🎉 Congratulations!")
            print(f"You guessed the fruit: {word}")
            break

        if check_loss(lives):

            print("\n💀 Game Over!")
            print(f"The correct fruit was: {word}")
            break