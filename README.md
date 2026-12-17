# V4 · Routing effects in a mixture of experts

**混合专家模型中的路由效应**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#V4) · Python 3.12 · NumPy 2.3.5

档案从公开变为封存，某层沿拒答方向的写入量增加 1.5。只换这层的路由，写入却减少 1。把路由器与专家拆开，就能重现这个反转。

When an archive file changes from public to sealed, a layer writes 1.5 more units along the refusal direction. Swapping only its routing lowers the write by one. Separate the router from the experts to reproduce this reversal.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO route_weights`。对已选中专家的指数权重重新归一化，保留未选专家的零权重。 将 `todo("route_weights")` 替换为你的表达式。

Find `# TODO route_weights` in `lab.py`. Renormalize the selected experts’ exponentiated logits while preserving zero weight outside the route. Replace `todo("route_weights")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

把 k 改为 1，比较路由变化和专家变化的贡献。

Set k to 1 and compare routing and expert contributions.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
