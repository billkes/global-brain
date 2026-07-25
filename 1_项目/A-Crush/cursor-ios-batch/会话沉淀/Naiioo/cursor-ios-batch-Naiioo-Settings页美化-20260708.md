# Naiioo：Settings 页 grouped 卡片美化（20260708）

> 包路径：`output/Naiioo-H5/Naiioo/` · `h5_shell` · kit `patterns/settings_list` grouped · 视觉锁 Terminal dark + Poiret One / Didact Gothic + neumorphism。

## 背景

Settings 页（`#/settings`）原为内联 style 的 `.c-zsnar-store-hero` + 平铺 `.c-zsnar-settings-row`（52px、无 leading icon、无分组、无 chevron），与已美化的 Drawer / Coin Store modal 视觉层级脱节，底部大量留白。

## 改动摘要

### `zsnar_panels/zsnar_core.js`

| 项 | 内容 |
|----|------|
| 图标 | 新增 `zsnar-mark-chevron`（trailing 导航暗示） |
| 行组件 | `settingsRow(opts)`：`c-zsnar-icon-wrap` + 纵向 title/sub + chevron 或 value；可点击项用 `button`，静态项用 `div.c-zsnar-settings__row--static` |
| 页面 | `renderSettings()` 重构为 Wallet / Legal / About 三组 + 页脚品牌区 |
| Hero | 复用 `.c-zsnar-store-hero` 结构（coin 图标 + value/label）；右侧 `.c-zsnar-settings__free-chip` 显示剩余 free actions |
| 页脚 | splash mark + Poiret wordmark + tagline，填充原先空白 |

### `zsnar_baseline.css`

- 新增 `c-zsnar-settings*` 系列（container、section kicker、grouped card、row、chevron、value、footer）
- 分组标题：11px uppercase、`chip-unselected-fg`（对齐 drawer section kicker 语义）
- 组容器：`c-zsnar-card` + `overflow: hidden`；行内 divider；`:active` 轻绿 tint + scale
- 组卡片 `:active` 不触发 card inset 阴影（避免整卡按下态）

## 合规

- 交互仍走 `data-action` 委托（`store-open` / `legal-nav`），与 drawer 行为一致
- 可点击行改为 `button type="button"`，符合 kit 禁裸 styled div 规则
- 未改 L0 baseline reset；未启用 scrollbar

## 反模式（本包教训）

- Settings hero 勿再写内联 `style="margin:16px;font-size:28px"` — 应复用 store hero 类 + 专用 modifier
- 平铺 `.c-zsnar-settings-row` 无 leading/trailing — 应对齐 `list_row` setting_row 变体（icon + column body + chevron）
- Version 行勿绑 `data-action` — 用 `--static` 避免误触 scale

## 可复用模式（h5_shell settings_list grouped）

1. Hero 与 Coin Store modal 共用 `.c-zsnar-store-hero` 视觉语言，余额与 free actions 分主次（value + chip）
2. 三组卡片：Wallet（IAP 入口）/ Legal（hash overlay）/ About（静态 value）
3. 页脚品牌区消化 fullscreen 页底部空白，与 drawer footer 版本号形成呼应

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
