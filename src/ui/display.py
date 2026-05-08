"""UI module for Wordle terminal display."""

from ..config import COLORS
from ..types import Feedback


def colorize_letter(letter: str, feedback: Feedback) -> str:
    """Colorize a single letter based on feedback."""
    color = COLORS[feedback]
    reset = COLORS["reset"]
    return f"{color}{letter}{reset}"


def display_guess(guess: str, feedback: list[Feedback]) -> None:
    """Display a single guess with color-coded feedback."""
    colored_letters = [
        colorize_letter(letter, feedback[i]) 
        for i, letter in enumerate(guess)
    ]
    print(" " + " ".join(colored_letters))


def display_grid(guesses: list[str], feedbacks: list[list[Feedback]]) -> None:
    """Display the full guess grid with color feedback."""
    print()
    for i, guess in enumerate(guesses):
        feedback = feedbacks[i]
        display_guess(guess, feedback)
    print()


def display_welcome() -> None:
    """Display welcome message and instructions."""
    print("=" * 40)
    print("       WORDLE - Terminal Edition")
    print("=" * 40)
    print("\nGuess the 5-letter word in 6 attempts.")
    print("After each guess, the color of the letters will change")
    print("to show how close your guess was to the word.")
    print()
    print(f"{COLORS['green']}Green{COLORS['reset']}  = Correct letter, correct position")
    print(f"{COLORS['yellow']}Yellow{COLORS['reset']} = Correct letter, wrong position")
    print(f"{COLORS['grey']}Grey{COLORS['reset']}   = Letter not in word")
    print()
    print("-" * 40)
    print()


def display_game_over(target: str, won: bool) -> None:
    """Display game result."""
    print("-" * 40)
    if won:
        print(f"{COLORS['green']}You won!{COLORS['reset']} The word was:")
    else:
        print(f"{COLORS['grey']}Game over!{COLORS['reset']} The word was:")
    print(f"\n  {COLORS['green']}{target}{COLORS['reset']}")
    print("-" * 40)


def display_invalid_guess(error: str) -> None:
    """Display error message for invalid input."""
    print(f"{COLORS['grey']}{error}{COLORS['reset']}")
