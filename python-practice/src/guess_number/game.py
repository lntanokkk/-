"""猜数字游戏的核心逻辑：不依赖命令行，方便测试和复用。"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Callable, Optional


@dataclass(frozen=True)
class Difficulty:
    """难度配置。frozen 防止运行时被意外修改。"""

    name: str
    lower: int
    upper: int
    max_attempts: int


DIFFICULTIES = {
    "easy": Difficulty("简单", 1, 50, 10),
    "normal": Difficulty("普通", 1, 100, 10),
    "hard": Difficulty("困难", 1, 200, 5),
}


def read_guess(
    prompt: str,
    lower: int,
    upper: int,
    input_fn: Optional[Callable[[str], str]] = None,
) -> int:
    """反复读取输入，直到得到 [lower, upper] 内的整数。

    这里故意不用 eval()：eval 会执行任意代码，是安全风险。
    input_fn 留到运行时再取值，避免默认参数在定义时绑定 input 导致无法 mock。
    """
    input_fn = input_fn or input
    while True:
        raw = input_fn(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("请输入整数，不要输入其他字符。")
            continue
        if not lower <= value <= upper:
            print(f"数字要在 {lower} 到 {upper} 之间，请重新输入。")
            continue
        return value


def play_round(
    difficulty: Difficulty,
    input_fn: Optional[Callable[[str], str]] = None,
    rng: Optional[object] = None,
) -> dict:
    """玩一局，返回结果字典。rng 和 input_fn 可注入，方便测试。"""
    input_fn = input_fn or input
    rng = rng or random
    secret = rng.randint(difficulty.lower, difficulty.upper)
    attempts = 0
    too_high = 0
    too_low = 0

    while attempts < difficulty.max_attempts:
        attempts += 1
        guess = read_guess(
            f"第 {attempts}/{difficulty.max_attempts} 次，猜一个数（{difficulty.lower}-{difficulty.upper}）：",
            difficulty.lower,
            difficulty.upper,
            input_fn,
        )
        if guess > secret:
            too_high += 1
            print("太大了，再小一点。")
        elif guess < secret:
            too_low += 1
            print("太小了，再大一点。")
        else:
            print(f"猜对了！用了 {attempts} 次。")
            return {
                "won": True,
                "secret": secret,
                "attempts": attempts,
                "too_high": too_high,
                "too_low": too_low,
            }

    print(f"机会用完，答案是 {secret}。")
    return {
        "won": False,
        "secret": secret,
        "attempts": attempts,
        "too_high": too_high,
        "too_low": too_low,
    }
