# Pawioo Journal / Household H5 UI 修复 + 详情页 undefined（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 产出路径 | `output/Pawioo-Flutter/Pawioo/assets/paaow_vault/` |
| 触发 | Journal 列表副标题 `undefined`、详情页 Phase KPI 显示 `undefined`、Legal 关不掉、内购页滚动、新建无宠空态等 |
| 结论 | 展示层统一 `labelForPhase` / `journalEntrySub` fallback；Legal overlay 委托修复；详情底栏 safe-area padding；save-log 补写 `movePhase`/`category` |

## 1. Legal 弹层关闭无效 ✅

**现象**：Terms / Privacy 弹层点关闭无反应。

**根因**：`c-paaow-legal-card` 上 `onclick="event.stopPropagation()"` 拦截冒泡，`#paaow-root` 委托收不到 `legal-close`。

**修复**：
- 去掉 legal / filter 面板 `stopPropagation`
- `legal-close` / `filter-close` 用 `overlayDismissBlocked()` 区分遮罩 vs 卡片内点击
- 关闭改 `router.dismissOverlay()`
- Kit：`data/static/h5_legal_kit/legal_render.js.snippet` 同步

## 2. Journal 列表副标题 `undefined` ✅

**根因**：`save-log` 未持久化 `editState.movePhase`、`editState.category`；列表直接拼 raw 字段。

**修复**：
- `save-log` 写入 `movePhase`、`category`
- 新增 `journalEntrySub(l)`、`labelForPhase()` 展示 helper
- A–Z 索引仅多宠时显示；条目 card / pill 样式

## 3. Household Pet 展示 ✅

- 1 只：全宽 solo card
- 2 只：双列 grid
- 3+：横滑
- 物种 / 房间 pill；chart 标题去偏蓝

## 4. Journal New Entry — 无宠空态 ✅

- `journalEditPetField()`：无宠时完整空状态 + 「Add pet profile」/「Go to Household」
- 有宠时隐藏后续表单；新建默认选中第一只宠；`afterMount` 同步 `editState.petId`

## 5. Journal 详情页展示有误 ✅

**现象**（截图）：Phase KPI 中间卡片显示 **`undefined`**；底部三按钮（Edit / Compare / Delete）距屏幕底过近。

**根因**：
```javascript
// 修复前 paaow_render.js renderJournalDetail
(phase ? phase.label : log.movePhase)
// movePhase 缺失时 JS 字符串拼接 → 字面量 "undefined"
```

**修复**（`paaow_panels/paaow_render.js` + `paaow_baseline.css`）：

| 改动 | 说明 |
|------|------|
| `journalPhaseLabel(log)` | `U.labelForPhase(log.movePhase) \|\| 'Day 0'` |
| 详情 KPI Phase | 改用 `journalPhaseLabel(log)` |
| `relocationDay` | 缺省 fallback `1` |
| `detailSignalBar` | 缺失值显示 `0/5`，禁 `undefined/5` |
| `renderCompare` meta | 复用 `journalEntrySub(log)`，禁 raw `movePhase` |
| CSS | `.c-paaow-page--full:has(.c-paaow-footer-bar--actions) > .c-paaow-scroll-body` 增加 `padding-bottom: calc(88px + var(--paaow-safe-bottom))` |

**旧数据**：仅展示层 fallback，不做 localStorage 迁移。

## 6. 内购页（Coin Store）滚动 ⚠️ 未闭环

- 尝试：`page--full` flex + `100dvh`；Store 专用 CSS；`bindStoreScroll()` 用 `window.innerHeight` 设 `#paaow-store-scroll` 高度
- 调试：`Paaow.ui.debugStoreScroll()` / `setStoreScrollDebug()`（默认开，`localStorage.paaow_debug_store='0'` 关）
- **状态**：用户反馈仍无法滚动；需 Console 看 `scrollable.canScroll`、touchmove/scrollTop，疑 WKWebView 高度链或 touch 被拦

## 7. 第 5 铁律 + 流水线（前期本会话）✅

- `h5-vault-compliance.mdc`、`cib-h5-legal-vault.mdc`、prompt/文档更新
- Pawioo 5 个 mdc；单测 15/15

## 关键文件

| 文件 | 角色 |
|------|------|
| `paaow_panels/paaow_render.js` | 页面渲染、Journal/Household/Legal/Store |
| `paaow_panels/paaow_core.js` | 路由、store、`labelForPhase`、`applySafeArea` |
| `paaow_baseline.css` | 布局、footer-stack、detail / store scroll |
| `paaow_entry.htm` | 点击委托、viewport-fit=cover |

## 验证清单

- [ ] `#/journal` 列表副标题无 `undefined`
- [ ] `#/journal/detail?id=…` Phase 显示 **Day 0** 或合法阶段名
- [ ] Compare 页 meta 无 raw undefined
- [ ] 详情底栏三按钮不贴 home indicator
- [ ] Legal 弹层可关
- [ ] Store 页滚动（待复测）

## 踩坑备忘（单包，未提纯 2_领域）

- H5 模板拼接 optional 字段：`(x ? x.label : obj.field)` 在 field 为 `undefined` 时会输出字符串 `"undefined"` → 必须用 `labelFor*(field) \|\| fallback`
- `save-log` 与展示 helper 字段集应对齐，否则旧条目缺字段
- Legal overlay：`stopPropagation` 与 `#paaow-root` 委托互斥

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
