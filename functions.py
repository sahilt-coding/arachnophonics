# ─────────────────────────────────────────────────────────────
# ArachnoPhonics — helper functions
#
# Build these out across L15–L17. The skeletons below are just
# enough to let main.py import them without crashing.
# ─────────────────────────────────────────────────────────────
import time

def introduction(name):
  print(f"""
==================================
  Welcome to ArachnoPhonics, {name}!
  Guess letters before the spider
  finishes weaving its web.
==================================
""")
  
def load_words(path):
    """Return a list of words read from `path` (one per line)."""
    # Provided helper — call this from main.py in L15.
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


def build_display(secret, guessed_letters):
    """Return the word with unguessed letters replaced by '_'."""
    # Provided helper — call this from main.py in L15.
    return " ".join(c if c in guessed_letters else "_" for c in secret)

def check_word(correct, incorrect, word, tries):
    guess = input("Guess a letter: ").upper()
    if guess in correct or guess in incorrect:
        print("You already guessed that.")
    elif guess in word:
        correct.append(guess)
    elif guess.isalpha() and len(guess) == 1:
        incorrect.append(guess)
        tries += 1
    else:
        print("Please enter a single letter.")
    return tries

def clear_screen():
    print("\n" * 50)

# TODO (L16): add a function that validates a single-letter guess.
# TODO (L17): add a function that asks the player if they want to play again.
