# Naiioo — Filter 弹窗美化（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · hash overlay `#/filter`

## 背景

Ledger / Inspiration 页 Filter 弹窗视觉粗糙：居中 veil + 内联样式、日期按钮重复文案、chip 行与 label 对齐不一致，与已美化的 Coin Store sheet、Legal Docket 层级脱节。

## 问题诊断

| 项 | 表现 |
|----|------|
| 容器 | `u-zsnar-veil-dialog` 居中 + sheet `position:relative` 破坏 bottom sheet 语义 |
| 样式 | `c-zsnar-filter-panel` 仅 3 条 CSS；大量 inline style |
| 交互 | sheet 上 `stopPropagation`（kit 不推荐） |
| 内容 | 「Date from: Pick」与上方 label 重复；chip-row 横向 scroll 不适合 sheet 内多选 |

## 方案（对齐 Coin Store sheet）

### 结构

- `c-zsnar-modal-scrim--filter` + `c-zsnar-sheet--filter`（底部 sheet，非居中 veil）
- Header：kicker（按 context：`Salon Ledger` / `Style Inspiration`）+ Poiret `Filter` 标题 + 活跃筛选 badge + close
- Body scroll：`c-zsnar-filter-panel__chips` wrap 布局；新增 **All salons** chip（`data-value=""`）
- 日期：**From / To** 双列 `c-zsnar-filter-date` neu 卡片，placeholder 类 `c-zsnar-filter-date__val--placeholder`
- Footer pinned：`Apply filters` + `Reset`

### 日期 picker 同步

- `openDatePicker` portal 改用同一套 `c-zsnar-sheet--filter` / `c-zsnar-sheet--filter-compact`
- 确认后更新 label 并移除 placeholder 类

## 改动文件

| 文件 | 改动 |
|------|------|
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | `renderFilter`、`openDatePicker` |
| `assets/zsnar_vault/zsnar_panels/zsnar_render.js` | 同上（保持双文件同步） |
| `assets/zsnar_vault/zsnar_baseline.css` | `--filter` scrim/sheet、filter panel、date cell、footer；`c-zsnar-filter-close` 复用 store-close 样式组 |

## 合规

- Overlay 栈不变：`render(base) + render(/filter)` hash 叠加
- 未删 L0 baseline reset；未启用 scrollbar 显示
- 移除 sheet `stopPropagation`；backdrop 仍靠 scrim `data-action="filter-close"`

## 验收建议

1. Ledger → Filter：底部 sheet、chip 换选不闪退、badge 计数正确
2. From/To 点选 → 日历 sheet 风格一致 → Confirm 回填
3. Apply / Reset / 关闭按钮 / 点遮罩均正常关闭 overlay

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
