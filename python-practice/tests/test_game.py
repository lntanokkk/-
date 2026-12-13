"""单元测试：运行 python -m unittest discover -s tests"""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from guess_number.game import DIFFICULTIES, Difficulty, play_round, read_guess


class FixedRandom:
    def __init__(self, secret):
        self.secret = secret

    def randint(self, lower, upper):
        return self.secret


class TestGuessNumber(unittest.TestCase):
    def test_read_guess_rejects_bad_then_accepts(self):
        with patch("builtins.input", side_effect=["abc", "0", "7"]):
            self.assertEqual(read_guess("猜：", 1, 10), 7)

    def test_play_round_win(self):
        inputs = iter(["41", "42"])
        result = play_round(
            DIFFICULTIES["normal"],
            input_fn=lambda _: next(inputs),
            rng=FixedRandom(42),
        )
        self.assertTrue(result["won"])
        self.assertEqual(result["attempts"], 2)

    def test_play_round_lose(self):
        inputs = iter(["1", "2"])
        short_game = Difficulty("测试", 1, 10, 2)
        result = play_round(
            short_game,
            input_fn=lambda _: next(inputs),
            rng=FixedRandom(9),
        )
        self.assertFalse(result["won"])


if __name__ == "__main__":
    unittest.main()
