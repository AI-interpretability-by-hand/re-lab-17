# 17 · Activation patching and score recovery

**激活替换与分差恢复**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#17) · Python 3.12 · Standard library · 标准库

只替换第一条路径上的激活，分差恢复了四分之一。只替换第二条也是四分之一。两条一起换，分差完全恢复。

Patching either path on its own recovers a quarter of the original gap. Patching both restores the entire gap.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO ratio`。按干预变化量除以干净样本和基线的分差计算恢复比例。分母绝对值不超过 0.05 时返回 None。 将 `todo("ratio")` 替换为你的表达式。

Find `# TODO ratio` in `lab.py`. Divide the intervention effect by the clean-to-baseline span. Return None when its absolute value is at most 0.05. Replace `todo("ratio")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

两次单独干预的效果之和与联合干预相同吗？

Does the joint edit match the sum of the two individual edits?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
