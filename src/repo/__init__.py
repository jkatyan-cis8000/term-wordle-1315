"""Word list repository for Wordle game."""

import random
from pathlib import Path
from ..config import WORDS_FILE


def load_words() -> list[str]:
    """Load words from the words.txt file."""
    filepath = Path(__file__).parent.parent / "config" / WORDS_FILE
    with open(filepath, "r") as f:
        words = [line.strip().upper() for line in f if line.strip()]
    return words


def get_random_word() -> str:
    """Get a random word from the word list."""
    words = load_words()
    return random.choice(words)


def is_valid_word(word: str) -> bool:
    """Check if a word exists in the word list."""
    words = set(load_words())
    return word.upper() in words
