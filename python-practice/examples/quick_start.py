"""非交互示例：用固定随机数演示一次游戏流程。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from guess_number.game import DIFFICULTIES, play_round


class FixedRandom:
    """测试/演示用：永远返回 42。"""

    def randint(self, lower, upper):
        return 42


if __name__ == "__main__":
    inputs = iter(["41", "42"])
    result = play_round(
        DIFFICULTIES["normal"],
        input_fn=lambda _: next(inputs),
        rng=FixedRandom(),
    )
    print("结果：", result)
