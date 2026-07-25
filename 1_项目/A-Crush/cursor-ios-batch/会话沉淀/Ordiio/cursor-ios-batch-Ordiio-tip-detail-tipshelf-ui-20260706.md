# Ordiio · Tip Detail / TipShelf 页面美化 + 圆环尺寸修复

> 日期：2026-07-06  
> 包：`output/Ordiio-Flutter/`  
> 改动文件：`maora_tip_detail_layer.dart` · `maora_tip_shelf_tab.dart`

## 背景

用户要求详情页与 TipShelf 列表页美化，对齐 `视觉蓝图.md` §11 Tip Detail / §12 TipShelf；后续反馈 Habit Fit Score 圆环视觉过小。

## Tip Detail（`MaoraTipDetailLayer`）

| 区域 | 做法 |
|------|------|
| Hero | `primaryContainer` 渐变卡片：zone chip + 标题 + preset 步骤摘要 |
| Meta | Wrap 芯片：刷新频率 / 预算 / 节奏 / 杂乱等级 |
| Habit Fit Score | 左侧圆环 + 右侧解读文案 + habit note |
| 分组卡片 | Template Details（图标行）· Before & After（空态占位框）· Photos（Room 全宽 + Before/After 并排占位）· Voice Reflection（audioplayers 播放/暂停） |
| 底部 | 固定 **Export Checklist Card** pill；Saved 时间戳 |

## TipShelf（`MaoraTipShelfTab`）

| 区域 | 做法 |
|------|------|
| 摘要 | 渐变卡片：已保存数 / 收藏数 / 当前筛选可见数 |
| 筛选 | `MaoraLiftedCard` + `MaoraSectionLabel` + `MaoraSegmentPills`（替代 FilterChip） |
| 列表行 | 72pt 圆 thumb（无图回退 technique asset）· 2 行标题 · zone/budget chip · 绿色 Fit 徽章 · 收藏星标 · duotone chevron |
| 空筛选 | 图标卡片 + **Clear filters** |
| AppBar | 居中 `titleLarge` · duotone 收藏切换 |

## 圆环尺寸修复

**现象**：88×88 容器内圆环仍约 36pt，内文 cramped，左侧留白过大。

**根因**：M3 `CircularProgressIndicator` 默认最小 36pt，Stack 内不会自动撑满父约束。

**修复**：
- 容器 **112×112**
- `SizedBox.expand` 包裹 `CircularProgressIndicator`（stroke 9pt）
- 内文 **34pt / 13pt**；Row `crossAxisAlignment: center`

> 同类踩坑见 [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls#Season goal 圆环]]（Paiooi 定稿：`CustomPaint` 或 `SizedBox.expand` 二选一）。

## 验证

- `dart analyze` 两文件无 error（仅 surfaceVariant deprecated info）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
