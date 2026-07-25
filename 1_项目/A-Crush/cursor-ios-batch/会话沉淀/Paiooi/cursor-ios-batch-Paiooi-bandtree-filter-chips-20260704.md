# Paiooi BandTree filter chips @ 375pt（audit-extra-7 · 2026-07-04）

## 验收

- Tab Shell 72pt side rail + ListView `padding: 16` → 内容区约 **271px**（375pt 机）。
- 6 枚 filter chip（All / Living / Bedroom / Study Nook / Kitchen / Bath）总宽约 **400px**，必超宽。

## 通过模式

| 区域 | 做法 |
|------|------|
| **Filter chips** | `SingleChildScrollView(scrollDirection: Axis.horizontal)` + 内层 `Wrap(spacing: 8)` |
| **Toolbar** | `Wrap(spacing: 8, runSpacing: 8)`（Expand all / Collapse all） |

横滑子树在 scroll 方向 **unbounded width**，chip 单行排布；viewport 窄于 intrinsic 宽时横滑，**无 RenderFlex overflow**。

## 易错

- 裸 `Row` 或 `Wrap` 无横滑 → 375pt + side rail 必溢。
- 空态早退（零 readings + All + 空搜索）不渲染 chip 行；测 overflow 须 seed readings 或改 filter/search 进入 ListView 分支。

## 文件

- `piaii_band_tree_layer.dart`
- `PiaiiStyleiiChip` → `piaii_shared_glyphs.dart`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
