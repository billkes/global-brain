# Pawioo · Category chart 详情页 + Household 入口卡片美化

> 日期：2026-07-07 · 活跃包 · `h5_shell` · 前缀 `paaow` · 路由 `#/household/chart` · `#/household`

## 背景

用户两次反馈 Category chart 需「设计/美化」：

1. **详情页** `#/household/chart`：单分类 100% 时圆环空白、KPI 与圆心数字重复、图例按钮 iOS 默认蓝色、整体层次弱
2. **Household 入口卡片**：左侧缩略图为纯色 beige 圆、与 Pet profiles 卡片视觉落差大、无数据预览

## 根因（饼图空白）

| 项 | 说明 |
|----|------|
| **现象** | 仅 1 条 journal、单分类占 100% 时，donut/饼图显示白圈，仅圆心数字 |
| **根因** | SVG `A` 弧命令无法绘制 360° 完整圆（起终点重合，路径为空） |
| **触发** | `buildPieSvg` 在 `slice === 2π` 时仍走单段 arc；Household 缩略图此前用非 donut 模式，同样中招 |

## 方案

### A. `buildPieSvg`（`paaow_core.js`）

1. `donutSeg`：span ≥ 2π 时拆成两段 180° 弧递归绘制
2. 非 donut 单切片 100%：改用 `<circle r="100" fill="…"/>`
3. 多分类：切片间加 gap（0.04 rad）；donut 加背景 track 环
4. 颜色索引：按 `CATEGORIES` 原始下标 `colorIdx[]`，避免饼图与图例色不一致

### B. 详情页 `renderChart`（`paaow_render.js` + CSS）

- 移除顶部 KPI pill（与圆心 `entries` 重复）
- 三栏统计：Entries / Active / Tracked
- 圆环外圈 `.c-paaow-chart-pie-ring` 光晕 + hero 渐变卡片
- 图例：进度条 + 百分比；无数据项 `--off` 置灰 + `disabled`
- 洞察文案：单分类 / 主导分类 ≥60% 时显示 `.c-paaow-chart-insight`
- 图例 button 显式 `color: var(--paaow-on-surface)` + `-webkit-appearance: none`（修 iOS 蓝字）

### C. Household 入口卡片 `renderHousehold`

- 独立 **Insights** section + `{logCount} entries` badge
- 缩略图改 `buildPieSvg(counts, { donut: true })`
- 卡片暖色渐变 + 橙色描边，对齐 Pet profiles 层次
- **Top signal** 行（如 `Hiding · 100%`）+ 5 色点预览（有数据亮起）
- 圆形橙色 chevron 按钮 `.c-paaow-household-chart-go`

## 包内改动

| 文件 | 要点 |
|------|------|
| `paaow_panels/paaow_core.js` | `donutSeg` 360° 拆分；track 环；slice gap；`colorIdx`；非 donut 满圆 |
| `paaow_panels/paaow_render.js` | `renderChart` 重构；`renderHousehold` Insights 区块 + chart 预览数据 |
| `paaow_baseline.css` | `.c-paaow-chart-*` 详情页组件族；`.c-paaow-household-chart-*` 入口卡片 |

## 验收要点

1. 1 条 Hiding 日志：详情页与 Household 缩略图均显示**完整橙色 donut**
2. 详情页图例文字为品牌棕色，非系统 link 蓝
3. Household 卡片可见 Top signal + 色点，点击进入详情页一致
4. 无数据：ghost 分段环 + empty callout；入口卡片色点全灰

## 跨包复用

- 凡 h5_shell **本地饼/环图** 须覆盖 **单切片 100%** 用例；详见 [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §9
- IAP/分析类 dashboard 缩略图优先 **mini donut** 而非实心圆占位

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-AutoSave锁定页美化-20260707]]（同 hero + section 设计语言）
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
