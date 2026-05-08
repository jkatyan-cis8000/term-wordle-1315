# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.

## Module Structure

- src/types/__init__.py: Type definitions (no exports needed for this simple project)
- src/config/words.txt: Daily word list (plaintext, 5-letter English words)
- src/config/__init__.py: Game configuration constants
- src/service/game.py: Game logic - word validation, guess evaluation, game state
- src/ui/display.py: Terminal rendering functions (color output, grid display)
- src/ui/input.py: Terminal input handling (guess validation, user prompts)
- src/runtime/main.py: Main entry point, orchestrates game flow

## Interfaces

### Game Service (src/service/game.py)
- `Game` class with:
  - `__init__(target_word: str)`: Initialize with solution
  - `make_guess(guess: str) -> list[str]`: Evaluate guess, returns feedback list
  - `is_game_over() -> bool`: Check if game ended
  - `is_won() -> bool`: Check if player won
  - `get_attempts_remaining() -> int`: Get remaining attempts
  - `get_target_word() -> str`: Reveal solution at game end

### UI Display (src/ui/display.py)
- `display_guess(guess: str, feedback: list[str]) -> None`: Print guess with colors
- `display_grid(guesses: list[str], feedbacks: list[list[str]]) -> None`: Show full board
- `display_welcome() -> None`: Show intro message
- `display_game_over(target: str, won: bool) -> None`: Show final result

### UI Input (src/ui/input.py)
- `get_guess(attempt: int) -> str`: Get valid 5-letter guess from user
- `sanitize_input(raw: str) -> str | None`: Validate and normalize input

## Shared Data Structures

### Feedback Codes
Each position in the feedback list is one of:
- `"green"`: correct letter in correct position
- `"yellow"`: correct letter in wrong position
- `"grey"`: letter not in word

Example: if target="APPLE" and guess="ALARM", feedback=["green","grey","yellow","grey","grey"]

### Game State
- Maximum attempts: 6
- Word length: 5 letters
- All words uppercase, English alphabet only

## External Dependencies

None - uses only Python standard library (sys, random).
