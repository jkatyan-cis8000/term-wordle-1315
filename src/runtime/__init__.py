"""Runtime layer - main entry point for Wordle game."""

import random
from ..config import WORD_LENGTH, MAX_ATTEMPTS, COLORS
from ..repo import get_random_word, load_words
from ..service import Game, evaluate_guess
from ..ui.display import (
    display_welcome,
    display_grid,
    display_game_over,
    display_invalid_guess,
    display_guess
)
from ..ui.input import get_guess


def play_game() -> None:
    """Main game loop."""
    # Pick a random word
    target = get_random_word()
    
    # Initialize game
    game = Game(target)
    
    # Show welcome screen
    display_welcome()
    
    # Game loop
    while not game.is_game_over():
        # Get user input
        guess = get_guess(len(game.attempts) + 1)
        
        # Make the guess
        try:
            feedback = game.make_guess(guess)
        except ValueError as e:
            display_invalid_guess(str(e))
            continue
        
        # Display the guess with feedback
        display_guess(guess, feedback)
        
        # Check if won
        if game.is_won():
            break
    
    # Game over
    display_game_over(target, game.is_won())


def main() -> None:
    """Application entry point."""
    print()
    print(f"{COLORS['green']}Welcome to WORDLE!{COLORS['reset']}")
    print()
    
    while True:
        play_game()
        
        # Ask to play again
        while True:
            response = input("\nPlay again? (y/n): ").strip().lower()
            if response in ("y", "yes"):
                print()
                break
            elif response in ("n", "no"):
                print(f"\nThanks for playing! {COLORS['green']}Goodbye!{COLORS['reset']}")
                return
            else:
                print("Please enter 'y' or 'n'.")


if __name__ == "__main__":
    main()
