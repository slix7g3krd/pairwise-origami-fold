# pairwise-origami-fold

## 领域

游戏、图形与多媒体

## 主题

折纸平台游戏的折叠碰撞与折痕求解

## 说明

折叠碰撞按动画子步连续扫掠、折痕求解顺序固定、旧面片碰撞体代际释放。

初始状态下 `game/origami.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
