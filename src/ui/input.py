"""UI module for Wordle input handling."""

from ..config import WORD_LENGTH


def sanitize_input(raw: str) -> str | None:
    """
    Sanitize and validate user input.
    
    Returns the sanitized word if valid, None otherwise.
    """
    word = raw.strip().upper()
    
    if not word:
        return None
    
    if not word.isalpha():
        return None
    
    if len(word) != WORD_LENGTH:
        return None
    
    return word


def get_guess(attempt: int) -> str:
    """
    Prompt user for a guess and return the sanitized word.
    Keeps prompting until valid input is received.
    """
    while True:
        prompt = f"Enter your guess (Attempt {attempt}): "
        raw = input(prompt)
        word = sanitize_input(raw)
        
        if word is not None:
            return word
        
        print("Invalid input. Please enter a 5-letter English word.")
