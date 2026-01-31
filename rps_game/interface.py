import random
from typing import Optional, Tuple

# emoji -> name
_choices = {
    "🪨": "rock",
    "📄": "paper",
    "✂️": "scissors"
}

# word/shortcut -> emoji
_synonyms = {
    "rock": "🪨",
    "r": "🪨",
    "paper": "📄",
    "p": "📄",
    "scissors": "✂️",
    "scissor": "✂️",
    "s": "✂️"
}


def normalize_choice(user_input: str) -> Optional[str]:
    """Normalize a user input (emoji or word) to canonical emoji.

    Returns the emoji string if valid, otherwise None.
    """
    if not user_input:
        return None
    user_input = user_input.strip()
    lowered = user_input.lower()
    if lowered in _synonyms:
        return _synonyms[lowered]
    if user_input in _choices:
        return user_input
    return None


def get_computer_choice() -> str:
    """Return a random choice as an emoji."""
    return random.choice(list(_choices.keys()))


def choice_name(emoji: str) -> str:
    """Return the human-readable name for an emoji choice."""
    return _choices.get(emoji, "unknown")


def determine_winner(user_emoji: str, computer_emoji: str) -> str:
    """Determine the winner.

    Returns one of: 'tie', 'user', 'computer'.
    """
    if user_emoji == computer_emoji:
        return "tie"

    wins = {
        "🪨": "✂️",
        "📄": "🪨",
        "✂️": "📄",
    }

    if wins.get(user_emoji) == computer_emoji:
        return "user"
    return "computer"


def play_round(user_input: str) -> Tuple[str, str, str]:
    """Play a single round given raw user input.

    Returns a tuple: (user_emoji, computer_emoji, result)
    where result is 'tie'|'user'|'computer'.
    """
    user_emoji = normalize_choice(user_input)
    if user_emoji is None:
        raise ValueError("Invalid choice")
    computer_emoji = get_computer_choice()
    result = determine_winner(user_emoji, computer_emoji)
    return user_emoji, computer_emoji, result
