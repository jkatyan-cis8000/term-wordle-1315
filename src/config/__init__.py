"""Wordle configuration constants."""

# Game settings
WORD_LENGTH = 5
MAX_ATTEMPTS = 6

# Word list file path
WORDS_FILE = "words.txt"

# Color codes for terminal output
COLORS = {
    "green": "\033[92m",
    "yellow": "\033[93m",
    "grey": "\033[90m",
    "reset": "\033[0m",
}
