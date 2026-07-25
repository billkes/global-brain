# Stoioo：Tab 根页 AppBar 固定底色（solid）（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · S04/S08/S14 Tab 根 · `navigation/app_bar`

## 现象

Scripts / Sessions / Archive 滚动时，固定标题栏无底色，列表卡片从「Scripts」标题与 filter 图标下方穿过，对比度不足。

## 根因

| 层 | 说明 |
|----|------|
| CSS | `.c-rvszp-header` 默认 `background: transparent`；仅 `.c-rvszp-header--solid` 为 `var(--rvszp-surface)` |
| render | Tab 根页 `appBar({ title, filter/settings })` **未传** `solid: true` |
| 滚动监听 | `afterMount` 仅对 `#rvszp-scroll-main` + `data-scroll="1"` 切换 solid；Tab 根 `<main class="c-rvszp-page">` 不满足 |

Sub 页（Detail / Adapt 等）已有 `solid: true`，问题仅 Tab 根。

## 修复（方案 A）

三个 Tab 根页 `appBar` 一律加 **`solid: true`**（含 skeleton 首帧）：

- `/scripts` — `renderScripts`
- `/sessions` — `renderSessions`
- `/archive` — `renderArchive`

## 组件规范落盘

已回写 `data/static/component_kit/navigation/app_bar.md` §h5_shell Tab 根页：`solid: true` 必开，禁透明 header 叠滚动列表。

## 反模式

- Tab 根页透明 header + 整页 `.c-rvszp-page` 内滚（内容穿标题）
- 指望 `#rvszp-scroll-main` 滚动监听覆盖 Tab 根（未挂 id / data-scroll）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Scripts列表item美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
