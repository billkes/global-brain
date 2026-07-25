# Naiioo — Inspiration 页风味滚动条与固定栏对比度修复（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · 产出：`output/Naiioo-H5`

## 现象

1. **Inspiration 主列表**右侧出现 iOS 系统风味纵向滚动条
2. **底部 TabBar**（及 footer-pinned）滑动时内容从下方/上方透出，导航文字与卡片标题对比度不足

## 根因

| 项 | 说明 |
|----|------|
| 滚动容器错位 | `.c-zsnar-page` 仅 `min-height:100dvh`，实际由 `body`/WKWebView `scrollView` 滚动；CSS `::-webkit-scrollbar { display:none }` 无法隐藏原生指示条 |
| scroll-collapse 失效 | `bindScrollCollapse()` 监听 `#zsnar-scroll-main`，但 Ledger/Insights 的 `<main>` 无该 id，且 body 滚动时 `main.scrollTop` 恒为 0 |
| AppBar 透明 | `.c-zsnar-appbar { background: transparent }`，内容滚入顶栏区域时标题与卡片 label 叠色 |
| footer-pinned 渐变 | `linear-gradient(transparent, …)` 上半透明，深色 masonry 图块滑过底部时可读性差 |
| 壳侧遗漏 | `zsnar_vault_dock_anchor.dart` 未调 `setVerticalScrollBarEnabled(false)`（《H5去风味规范》§7 要求） |

与 Welcome 页 body 溢出同类，见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-welcome-legal-ui差异化-20260708]] §4；本次扩展到 **Tab 根页**（Inspiration / Ledger / Insights）。

## 修复

### `zsnar_baseline.css`

- `html, body, #zsnar-shell-root`：`height:100%` + `overflow:hidden` + `scrollbar-width:none`
- `.c-zsnar-page`：改为 `height:100dvh` + `overflow-y:auto` 内滚，隐藏 webkit scrollbar
- `.c-zsnar-chip-row` / `.c-zsnar-pinned-strip`：横向区补 scrollbar 隐藏
- `.c-zsnar-appbar`：默认实底 `var(--zsnar-surface)` + `border-bottom`
- `.c-zsnar-tabbar` / `.c-zsnar-footer-pinned`：实色底 + `box-shadow`，去掉 footer 透明渐变

### `zsnar_core.js`

- Ledger / Insights 的 `<main>` 补 `id="zsnar-scroll-main"`
- `bindScrollCollapse`：`/insights` 纳入；首屏 `sync()` 一次

### Flutter `zsnar_vault_dock_anchor.dart`

- `WebKitWebViewController.setVerticalScrollBarEnabled(false)`
- `setHorizontalScrollBarEnabled(false)`

## 验收

- [ ] 模拟器 Inspiration / Ledger / Insights：无右侧系统滚动条
- [ ] 快速纵向滑动：TabBar 与 AppBar 下无卡片标题/深色图块透出
- [ ] `audit_h5_deflavor_baseline.py` PASS（未改 L0 禁区：仍禁 `scrollbar display:block`）

## 关联

- 规范：《H5去风味规范》§4 · §7 · `component_kit/baseline.md` §H5
- 包规则：`h5-deflavor.mdc` iron-7

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
