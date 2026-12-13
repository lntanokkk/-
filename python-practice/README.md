# Python 入门练习：猜数字游戏

一个适合 Python 初学者的猜数字游戏，代码按“核心逻辑 / 命令行入口 / 示例 / 测试 / 文档”分类整理。

## 目录结构

```text
python-practice/
├── README.md                 # 本文件
├── THIRD_PARTY_NOTICES.md    # 开源来源与 MIT 许可声明
├── .gitignore
├── src/
│   └── guess_number/
│       ├── __init__.py       # 包导出
│       ├── game.py           # 核心逻辑：难度、输入校验、单局流程
│       └── cli.py            # 命令行交互
├── examples/
│   └── quick_start.py        # 非交互演示
├── tests/
│   └── test_game.py          # 单元测试
└── docs/
    └── learning-notes.md     # 类似项目调研与优化笔记
```

## 运行

```bash
# 交互玩游戏
python -m guess_number.cli

# 非交互演示（需先把 src 加入 PYTHONPATH，或直接运行示例文件）
python examples/quick_start.py

# 单元测试
python -m unittest discover -s tests
```

`cli.py` 支持 `easy / normal / hard` 三档难度，输入会被校验为指定范围内的整数；不合法输入不会导致程序崩溃。

## 覆盖的 Python 知识点

- `random.randint()` 生成随机数
- `while` 循环与 `for` 思路
- `if / elif / else` 条件判断
- `try / except ValueError` 处理输入异常
- 函数拆分与 `dataclass`
- 单元测试与依赖注入（注入 `input_fn`、`rng`）

## 来源与许可

项目设计参考了 GitHub 上的 MIT 许可项目，核心代码为重新实现。详见 `THIRD_PARTY_NOTICES.md` 与 `docs/learning-notes.md`。
