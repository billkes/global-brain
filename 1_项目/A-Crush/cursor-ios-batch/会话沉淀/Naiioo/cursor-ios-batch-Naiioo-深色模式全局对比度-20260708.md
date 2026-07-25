# Naiioo — H5 深色模式全局对比度提升（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · 产出：`output/Naiioo-H5`

## 现象

系统深色模式下，大部分视图「有对比但偏糊」：卡片、列表、输入框、TabBar、Sheet 与背景层级拉不开，次要文字偏暗，边线与阴影几乎不可见。

## 根因

| 项 | 说明 |
|----|------|
| surface 层级过近 | dark token：`#0D1117` / `#161B22` 仅差一档灰阶 |
| outline 偏弱 | `--zsnar-outline: #484F58` 与 surface-variant 对比不足 |
| 次要文字偏暗 | `--zsnar-chip-unselected-fg: #8B949E` 在深色底上可读性一般 |
| 组件无显式边线 | card / modal / sheet 仅靠 neu 阴影分层，暗色下阴影过淡 |
| 硬编码浅阴影 | tabbar / footer-pinned `rgba(13,17,23,0.06)` 在深色几乎无效 |

主题机制：`zsnar_entry.htm` `color-scheme: light dark` + `zsnar_baseline.css` `@media (prefers-color-scheme: dark)` token 覆盖；无 JS 主题切换。

## 修复（`zsnar_baseline.css`）

### Token 调整（dark `:root`）

- `--zsnar-surface: #080B10`，`--zsnar-surface-variant: #1C2430`
- `--zsnar-on-surface: #F7FAFC`，`--zsnar-outline: #687384`
- chip 未选：`bg #252E3C` / `fg #C2CBD8`；disabled 同步提亮
- neu 阴影加强；新增 `--zsnar-elevated-border: rgba(104,115,132,0.55)`
- Legal / Welcome / Export 页渐变与 meta 文字同步对齐新色阶

### 组件补强（同 `@media` 块）

- card / modal / sheet / icon-wrap：`border: 1px solid var(--zsnar-elevated-border)`
- input / textarea：默认 `border-color` 可见（focus 仍走 primary）
- appbar / tabbar / footer-pinned：加深 `box-shadow`
- store-tile、store/filter/wheel sheet：加深阴影与边线

### 局部同步

- Welcome pass-ticket 深色底与金边提亮
- Export 页背景渐变改用 `#080B10` / `#1C2430`

## 验收

- [ ] 系统深色：Inspiration / Ledger / Settings / Store / Filter / Welcome 卡片与背景可辨
- [ ] 次要标签、列表 sub、chip 未选文字可读
- [ ] 浅色模式视觉无回归
- [ ] `audit_h5_deflavor_baseline.py` PASS（仅改色值与阴影，未动 L0 禁区）

## 关联

- 前序固定栏对比度：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5滚动条与固定栏对比度-20260708]]
- 主题启动：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell启动与主题-20260708]]
- 规范：`h5-deflavor.mdc` iron-7（美化只改色值）

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
