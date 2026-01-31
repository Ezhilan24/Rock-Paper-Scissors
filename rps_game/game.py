from .interface import (
    normalize_choice,
    get_computer_choice,
    choice_name,
    determine_winner,
    play_round,
)
from typing import Tuple


class RPSGame:
    """Simple programmatic interface to the Rock-Paper-Scissors game.

    Methods:
    - `play(user_input)` -> (user_emoji, computer_emoji, result)
    - `normalize(user_input)` -> emoji or None
    - `random_choice()` -> emoji
    - `name(emoji)` -> human-readable name
    - `determine(user_emoji, computer_emoji)` -> 'tie'|'user'|'computer'
    """

    def play(self, user_input: str) -> Tuple[str, str, str]:
        return play_round(user_input)

    def normalize(self, user_input: str):
        return normalize_choice(user_input)

    def random_choice(self) -> str:
        return get_computer_choice()

    def name(self, emoji: str) -> str:
        return choice_name(emoji)

    def determine(self, user_emoji: str, computer_emoji: str) -> str:
        return determine_winner(user_emoji, computer_emoji)
