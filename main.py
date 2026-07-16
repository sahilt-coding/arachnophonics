# ─────────────────────────────────────────────────────────────
# ArachnoPhonics — main game loop
#
# Hangman-style word guessing game. Each wrong guess adds a
# body part to the spider (see spiderDraw.py — 7 stages total,
# 0 = empty web, 6 = full spider / game over).
#
#   L15  Pseudocode + setup   — load words, pick a secret, set up
#                               display word with underscores
#   L16  Letter-guessing      — prompt for guess, reveal letters,
#                               count wrong guesses, draw spider
#   L17  Win / Lose / Replay  — end states + play-again loop
# ─────────────────────────────────────────────────────────────

# TODO (L15, checklist step 1): import the tools main.py needs —
#   the random module, the spiderDraw module (alias it as sd),
#   and load_words + build_display from functions.
import random
import spiderDraw as sd
import time
from functions import load_words, build_display, check_word, introduction, clear_screen

# TODO (L15, checklist step 2): SPIDER_STAGES — a list of the seven
#   spider functions from sd (sd.spider_0 … sd.spider_6) as
#   references, no parentheses. See the Core Concept example.

SPIDER_STAGES = [
    sd.spider_0, sd.spider_1, sd.spider_2,
    sd.spider_3, sd.spider_4, sd.spider_5, sd.spider_6,
]
MAX_WRONG = 6


def play_round():
    introduction(input("Your name: "))
    # TODO (L15, checklist step 3): load the words from "words.txt"
    #   with load_words(...) and store the returned list.
    filewords = load_words("words.txt")
    # TODO (L15, checklist step 4): pick a secret word —
    #   random.choice(words), upper-cased.
    word = random.choice(filewords).upper()
    # TODO (L15, checklist step 5): game-state variables —
    #   guessed_letters = [], wrong = 0, and a game = True sentinel.
    correct = []
    incorrect = []
    tries = 0
    game = True
    # TODO (L15, checklist step 6): a `while game:` loop that prints the
    #   current spider stage (SPIDER_STAGES[wrong]()) and the
    #   underscored word (build_display(secret, guessed_letters)).
    #   Set game = False after one pass for now — real guessing
    #   arrives in L16.
    while game:
      SPIDER_STAGES[tries]()
      print((build_display(word, correct)))
      tries = check_word(correct, incorrect, word, tries)
      
      if "_" not in build_display(word, correct):
        print("Congrats, you won!")
        game = False
        
      elif tries >= MAX_WRONG:
        print("The spider has devoured you!")
        game = False
      time.sleep(1)
      clear_screen()

    # TODO (L16): main guess loop — ask for a letter, update state,
    # redraw the spider, end when word complete or wrong == MAX_WRONG.


def main():
    # TODO (L17): play_round() inside a play-again loop.
  again = "yes"
  while again == "yes":
    play_round()
    again = input("Do you want to play again?(yes/no): ")
  print("Thanks for playing!")


if __name__ == "__main__":
    main()
