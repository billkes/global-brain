# Naiioo：Compare 页美化（20260708）

> 包路径：`output/Naiioo-H5/Naiioo/` · `h5_shell` · 路由 `#/ledger/compare` · 视觉锁 Terminal dark + Poiret One / Didact Gothic + neumorphism + flip 220ms。

## 背景

Compare 页（侧栏「Compare · Side-by-side shade review」）原为两个空白 `.c-zsnar-card` 写死文案「Select a session」，无 hero、无 VS 对比感、无操作引导，底部大面积留白；选中 session 后卡片信息过少（仅 color dot + 两行文字），且 flip 卡片初始带 `--flipped` 但无 afterMount 解除，动画未生效。

## 改动摘要

### `zsnar_panels/zsnar_core.js` / `zsnar_render.js`（双份同步）

| 项 | 内容 |
|----|------|
| 组件 | `compareSlotEmpty` / `compareSlotFilled` / `compareSummaryHtml` / `compareStepsHtml` |
| Hero | `.c-zsnar-compare-hero`：深色渐变 + Poiret 标题 + compare 图标容器 |
| 对比区 | A/B 槽位 + 中央 `VS` 徽章；空槽为 `button[data-action=compare-slot-pick]` |
| 已选槽 | 色块或 session 首图、沙龙/色号/预约/status、「View session」链回详情 |
| 底部 | 双选完成 → Quick contrast 四格摘要；否则 → How to compare 三步 + CTA |
| Ledger 联动 | `comparePick` 模式下顶部 green banner + 列表行改 `compare-pick` + chevron |
| 交互 | `handleCompareSlotPick`：无 session 跳新建；仅 A 已选时 B 槽直进 pick 第二项 |
| 动画 | `afterMount('/ledger/compare')` 双 rAF 移除 `.c-zsnar-flip__inner--flipped` |

### `zsnar_baseline.css`

- 新增 `c-zsnar-page--compare`、`c-zsnar-compare-hero*`、`c-zsnar-compare-stage`、`c-zsnar-compare__vs`
- 新增 `c-zsnar-compare-slot*`（empty 虚线槽 / filled 卡片 / swatch / photo / link）
- 新增 `c-zsnar-compare-summary*`、`c-zsnar-compare-steps*`
- 新增 `c-zsnar-compare-pick-banner*`、`c-zsnar-list-row--compare-pick`、`c-zsnar-list-row__trailing`
- 窄屏（≤389px）单列隐藏 VS 徽章

## 合规

- 空槽与 CTA 均用 `c-zsnar-btn` / `button type="button"` + `data-action`，无裸 styled 交互
- 未改 L0 baseline reset；未启用 scrollbar
- flip 动画沿用 `--zsnar-flip-ms: 220ms` 视觉锁

## 反模式（本包教训）

- Compare 空态勿再用裸 `.c-zsnar-card` 单行文案 — 应对齐 empty_state + 可点击 slot 模式
- flip 卡片若 HTML 初始带 `--flipped`，必须在 `afterMount` 解除，否则内容镜像且动画无效
- 仅 session 详情页 Compare 按钮不足 — Ledger 在 `comparePick` 态应允许列表直选第二项

## 可复用模式（h5_shell 双选对比页）

1. Hero（insights/compare 共用渐变语言）+ 双槽 stage + VS + 条件底部（步骤 vs 摘要）
2. `comparePick` 全局态 + Ledger banner + 列表 action 切换，缩短二选路径
3. slot empty 用 dashed border + icon-wrap + hint + chevron，与 masonry/card 空态区分

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
