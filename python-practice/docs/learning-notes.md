# 类似项目调研与优化笔记

## 1. 搜索范围与方法

在 GitHub 搜索 `number guessing game python in:name,description`，按 star 降序，共得到 12268 个结果（搜索时间：2026-12-13）。另一次 `guess number game language:python` 搜索共 24270 个结果，结构化读取了前 10 条的仓库名、star、许可证、语言、推送时间、描述字段。

## 2. 实际候选（带真实数据）

| 项目 | Star | 许可 | 最后推送 | 结论 |
|---|---:|---|---|---|
| venkat-0706/Number-Guessing-Game---Python | 25 | MIT | 2026-01-26 | 采纳：函数拆分、重玩、统计；代码重写 |
| akvsx/Number-Guessing-game | 23 | MIT | 2024-07-16 | 只采纳难度分级思路；源码有 bug |
| s-shemmee/Number-Guessing-Python | 11 | MIT | 2024-09-07 | 仅作反面教材：`eval(input())` 有安全风险 |
| Hazrat-Ali9/Number-Guessing-Game | 85 | 无许可证 | 2025-05-06 | 不复用代码，只参考功能描述 |
| alexa-samples/skill-sample-python-highlowgame | 21 | NOASSERTION | 2023-04-18 | 不复用代码 |

## 3. 学到的优点

- `venkat-0706` 用 `play_game()` + `main()` 分离单局与重玩循环，结构清晰。
- `venkat-0706` 用 `try/except ValueError` 处理非数字输入，不会直接崩溃。
- `akvsx` 尝试加入难度、积分、电脑对手，思路比单一循环丰富。
- `s-shemmee` 用 `yes_words` / `no_words` 列表接受多种确认词，交互更友好。

## 4. 发现的问题与优化

1. **范围校验缺失**：`venkat-0706` 提示“1 到 100”，但输入 999 也会被接受。本项目在 `read_guess()` 中校验上下界。
2. **无限循环**：`venkat-0706` 只有猜对才结束，没有尝试次数上限。本项目用 `Difficulty.max_attempts` 限制次数。
3. **除零与循环混乱**：`akvsx` 的 `75 % max_value` 在输入 0 时会除零；`for` 循环里又修改 `remaining_attempts`。本项目不复制该实现，改用冻结的 `Difficulty` 配置。
4. **安全风险**：`s-shemmee` 使用 `int(eval(input(...)))`，`eval` 会执行任意代码。本项目只用 `int()`。
5. **可测试性**：原项目逻辑和输入耦合。本项目把 `input_fn` 和 `rng` 做成可注入参数，因此能写单元测试。
6. **分类结构**：原项目多为单文件。本项目拆成 `src/`、`examples/`、`tests/`、`docs/`，便于后续扩展。

## 5. 许可处理

只复用 MIT 许可项目的“思路”，核心代码重新实现；保留原版权声明与 MIT 全文于 `THIRD_PARTY_NOTICES.md`。无许可证和 NOASSERTION 项目未复用代码。
