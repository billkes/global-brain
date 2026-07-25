# Naiioo：Ledger 页美化（20260708）

> 包路径：`output/Naiioo-H5/Naiioo/` · `h5_shell` · 路由 `#/ledger` · 视觉锁 Poiret One / Didact Gothic + neumorphism + Terminal green + gold accent。

## 背景

Ledger 列表页相对 Insights / Inspiration 偏「骨架页」：无 hero、列表为全宽 `border-bottom` 平铺行、Chip 非 pill、AppBar 未用 display 字体；`zsnar_entry.htm` 未加载 Google Fonts，Art Deco 品牌感弱。Compare 二选模式下仅有 green banner，整体留白大。

## 改动摘要

### `zsnar_entry.htm`

- 接入 `Poiret One` + `Didact Gothic`（preconnect + Google Fonts link）

### `zsnar_panels/zsnar_core.js`

| 项 | 内容 |
|----|------|
| `appBar` | 可选 `displayTitle` → `c-zsnar-appbar__title--display` |
| 辅助函数 | `ledgerSectionHead` / `ledgerHeroHtml` / `ledgerSessionRowHtml` |
| `renderLedger` | Hero（非 comparePick）+ 分区标题 + pill chip 行 + 卡片列表容器 |
| 列表行 | Poiret 标题、独立 status/voice 标签行、色点金边、始终 chevron |
| 移除 | `ledgerNextStepsHtml` 及 Next Steps 区块（用户明确要求不展示） |

### `zsnar_baseline.css`

- `c-zsnar-appbar__title--display`
- `c-zsnar-page--ledger` 下 chip pill + 选中 gold 描边
- `c-zsnar-ledger-hero*`（对齐 insights-hero 渐变语言）
- `c-zsnar-ledger-section*`、`c-zsnar-ledger-list*`、`c-zsnar-color-dot--ledger`
- compare-pick 行高亮；已删 `c-zsnar-ledger-actions*`

## 合规

- 交互仍用 `button` + `data-action`，无裸 styled 控件
- 未改 L0 baseline reset / scrollbar 禁令
- AppBar 保持 `position: fixed`

## 反模式（本包教训）

- Ledger 勿再裸 `.c-zsnar-list-row` 全宽分割线 — 应对齐 `insights-recent` 卡片容器
- 字体变量声明不等于加载 — H5 须在 `zsnar_entry.htm` 显式引 Google Fonts
- Hero 快捷 CTA 已足够，勿在空/少数据态重复堆 Next Steps 三格（用户反馈冗余）

## 可复用模式（h5_shell 列表 Tab）

1. Tab 根页：Hero + section head + 卡片化 list（与 Insights 共用渐变/neu 语言）
2. 特殊模式（comparePick）：隐藏 hero，保留 banner + 列表 action 切换
3. `displayTitle` 供 AppBar 在 Ledger 等主 Tab 使用 Poiret One

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
