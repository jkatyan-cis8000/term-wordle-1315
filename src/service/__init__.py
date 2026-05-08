"""Service layer for Wordle game logic."""

from ..types import Feedback
from ..repo import is_valid_word


def evaluate_guess(guess: str, target: str) -> list[Feedback]:
    """
    Evaluate a guess against the target word.
    
    Returns a list of feedback for each position:
    - "green": correct letter in correct position
    - "yellow": correct letter in wrong position
    - "grey": letter not in word or used up
    """
    if len(guess) != 5 or len(target) != 5:
        raise ValueError("Both words must be 5 letters")
    
    guess = guess.upper()
    target = target.upper()
    
    feedback: list[Feedback] = ["grey"] * 5
    target_chars: list[str | None] = list(target)
    guess_chars = list(guess)
    
    # First pass: find greens (correct position)
    for i in range(5):
        if guess_chars[i] == target_chars[i]:
            feedback[i] = "green"
            target_chars[i] = None  # Mark as used
            guess_chars[i] = None
    
    # Second pass: find yellows (wrong position)
    for i in range(5):
        if guess_chars[i] is not None:
            if guess_chars[i] in target_chars:
                feedback[i] = "yellow"
                # Remove the first occurrence
                target_chars[target_chars.index(guess_chars[i])] = None
    
    return feedback


class Game:
    """Wordle game state and logic."""
    
    def __init__(self, target_word: str):
        """Initialize game with the target word."""
        self.target = target_word.upper()
        self.attempts: list[str] = []
        self.feedback_list: list[list[Feedback]] = []
        self.max_attempts = 6
        self.game_over = False
        self.won = False
    
    def make_guess(self, guess: str) -> list[Feedback]:
        """Submit a guess and return feedback."""
        if self.game_over:
            raise RuntimeError("Game is already over")
        
        guess = guess.upper()
        
        if len(guess) != 5:
            raise ValueError("Guess must be 5 letters")
        
        if not is_valid_word(guess):
            raise ValueError("Invalid word")
        
        if guess in self.attempts:
            raise ValueError("Already guessed that word")
        
        feedback = evaluate_guess(guess, self.target)
        self.attempts.append(guess)
        self.feedback_list.append(feedback)
        
        if guess == self.target:
            self.game_over = True
            self.won = True
        elif len(self.attempts) >= self.max_attempts:
            self.game_over = True
        
        return feedback
    
    def is_game_over(self) -> bool:
        """Check if the game has ended."""
        return self.game_over
    
    def is_won(self) -> bool:
        """Check if player won."""
        return self.won
    
    def get_attempts_remaining(self) -> int:
        """Get number of remaining attempts."""
        return self.max_attempts - len(self.attempts)
    
    def get_target_word(self) -> str:
        """Get the target word (revealed at game end)."""
        return self.target
