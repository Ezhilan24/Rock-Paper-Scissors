import unittest
from rps_game import (
    normalize_choice,
    get_computer_choice,
    determine_winner,
    play_round,
    RPSGame,
)

EMOJIS = ("🪨", "📄", "✂️")


class TestRPSGame(unittest.TestCase):
    def test_normalize_choice(self):
        self.assertEqual(normalize_choice("rock"), "🪨")
        self.assertEqual(normalize_choice("r"), "🪨")
        self.assertEqual(normalize_choice("📄"), "📄")
        self.assertIsNone(normalize_choice("banana"))

    def test_get_computer_choice(self):
        c = get_computer_choice()
        self.assertIn(c, EMOJIS)

    def test_determine_winner(self):
        self.assertEqual(determine_winner("🪨", "✂️"), "user")
        self.assertEqual(determine_winner("🪨", "📄"), "computer")
        self.assertEqual(determine_winner("📄", "📄"), "tie")

    def test_play_round_valid_and_invalid(self):
        user, comp, result = play_round("rock")
        self.assertIn(user, EMOJIS)
        self.assertIn(comp, EMOJIS)
        self.assertIn(result, ("user", "computer", "tie"))
        with self.assertRaises(ValueError):
            play_round("invalid-input")

    def test_RPSGame_class(self):
        g = RPSGame()
        user, comp, result = g.play("paper")
        self.assertIn(user, EMOJIS)
        self.assertIn(comp, EMOJIS)
        self.assertIn(result, ("user", "computer", "tie"))


if __name__ == "__main__":
    unittest.main()
