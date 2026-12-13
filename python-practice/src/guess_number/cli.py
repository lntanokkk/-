"""命令行入口。"""

from .game import DIFFICULTIES, play_round


def choose_difficulty() -> str:
    print("请选择难度：")
    for key, value in DIFFICULTIES.items():
        print(f"  {key}: {value.name}（{value.lower}-{value.upper}，{value.max_attempts} 次机会）")
    while True:
        choice = input("输入 easy / normal / hard：").strip().lower()
        if choice in DIFFICULTIES:
            return choice
        print("没有这个难度，请重新输入。")


def ask_play_again() -> bool:
    while True:
        answer = input("再玩一次？(y/n)：").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("请输入 y 或 n。")


def main() -> None:
    print("=== 猜数字游戏 ===")
    while True:
        key = choose_difficulty()
        play_round(DIFFICULTIES[key])
        if not ask_play_again():
            print("谢谢游玩！")
            break


if __name__ == "__main__":
    main()
