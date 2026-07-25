# Pawioo · H5 点击交互反馈优化（20260707）

> 活跃包 · `task.csv` 在列 · `output/Pawioo-Flutter/`

## 背景

用户反馈：多处可点击区域缺少按压反馈，交互过于静态。

## 根因

1. **CSS 覆盖不全**：部分卡片/按钮仅有 `cursor:pointer`，无 `:active` 或 `transition`；主/次按钮、Tab、顶栏、Chip 等原子组件缺失统一按压态。
2. **iOS WebView `:active` 不稳定**：全局 `-webkit-tap-highlight-color: transparent` 后，纯 CSS `:active` 在 WKWebView 上反馈弱或缺失。

## 修复

### 1. `paaow_baseline.css` — 统一 Tap Token + 按压态

新增设计 token：

- `--paaow-tap-ms` / `--paaow-tap-ease` / `--paaow-tap-scale-btn` / `--paaow-tap-scale-card` / `--paaow-tap-scale-tab`

覆盖范围（120ms 过渡 + 缩放/亮度/背景变化）：

| 类别 | 选择器示例 |
|------|------------|
| 按钮原子 | `.u-paaow-tap-primary`、`.u-paaow-tap-secondary`、`.u-paaow-tap-danger`、`.u-paaow-tap-hex`、`.u-paaow-tap-fab` |
| 导航 | `.c-paaow-tab-item`、`.u-paaow-bar-action` |
| 列表/卡片 | `.c-paaow-home-entry`、`.c-paaow-journal-entry`、`.c-paaow-household-pet-card`、`.c-paaow-ref-card`、`.c-paaow-store-sku` 等 |
| 筛选/设置 | `.c-paaow-filter-close`、`.c-paaow-settings-row`、`.c-paaow-chart-legend-item` |
| 其他 | `.u-paaow-mark-chip`、`.c-paaow-rail-letter`、`.c-paaow-legal-link`、欢迎页 checkbox |

### 2. `paaow_entry.htm` — pointer 按压类

在 `#paaow-root` 委托 `pointerdown` / `pointerup` / `pointercancel` / `touchmove`，按下时加 `.u-paaow-tap-press`，与 CSS `:active` 共用同一套样式。

按压选择器（节选）：

```text
button:not(:disabled):not(.c-paaow-settings-row--static):not([data-empty="1"]),
[data-route],[data-action],[data-product],[data-chip],…
```

排除：`data-empty="1"` 占位按钮、静态 settings 行。

## 改动文件

- `Pawioo/assets/paaow_vault/paaow_baseline.css`
- `Pawioo/assets/paaow_vault/paaow_entry.htm`

## 验收

- [ ] 首页入口卡片、快捷按钮、底部 Tab 按压有缩放/变暗
- [ ] Journal / Household / Reference / Store 列表项按压有反馈
- [ ] 主/次按钮、Chip、顶栏返回/设置按压有反馈
- [ ] iOS Simulator 真机 WebView 与桌面 Safari 行为一致

## 跨包复用

共性已追加 [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §6。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
