# Quiloo · H5 交互收尾与激进性能（20260709）

> 已归档 · `output/Quiloo-Swift/Quiloo/` · `h5_swift_shell` · 主文件 `h5_site/pyquy_entry.htm`

## 背景

同一会话内连续迭代 Path 详情、New Sheet 书体锁定、Inkstone 视觉、内购页、左侧滚动条重复、以及 **激进性能**（体感优先）。改动集中在 `pyquy_entry.htm`，Swift 壳未动。

## 1. Path 详情 · 步骤卡片 + 下方详情

### 需求

- 进入 `#/paths/:id` 自动滚到**第一个未完成**步骤（`pathNextStepIndex` = `stepIndex + 1`）
- 下方空白区展示当前步骤详细介绍（四书体 copy 库）
- 滑动/点击卡片同步更新详情；底部「Begin timed sheet」保留

### 实现

| 项 | 说明 |
|----|------|
| 布局 | `c-pyquy-page--pathDetail` · `#pyquy-step-snap` 横滑 · `#pyquy-step-detail` · sticky CTA |
| 绑定 | `afterMount` → `bindPathStepDetail(styleId)`（`/paths/` 且非 overlay） |
| 初始焦点 | `setActive(pathNextStepIndex(p), false)` 双 rAF |

## 2. New Sheet · 带 styleId 跳过选书体

### 需求

从 Path「Begin timed sheet」或带 `styleId` 入口进入时，**不可换书体**属正常，但应**直接进入 Step 2（时长/练笔）**，不要先停 Step 1 再跳。

### 实现

- `composeStyleLocked` + `afterMount`：`params.styleId` 时 `composeStep=1`
- `renderCompose`：锁定态只显示书体 Tag（不可点）；Back 在 Step 1 且 locked 时 `history.back()`
- 书体列表（Script Ladder）仍进 `#/paths/:id`，不改为直达 New Sheet

## 3. Inkstone Vault · 砚台圆圈美化

### 问题

多层椭圆堆叠 + 「Awaiting grind」贴边，视觉发假。

### 修复

- 结构：`inkstone-body` → `inkstone-well` → `pool` + `stats/ledger` 分离
- 空墨（0 drops）：空池渐变，隐藏 ink 层动画
- 移除旧 `inkstone-rim` 一体布局

## 4. 内购页 · 去掉固定 Add Ink

- `renderStore()` 移除底部 `stickyFoot`「Add Ink · $price」
- 购买仍走各 `refillSlip` 右侧价格按钮（`store-buy`）

## 5. 左侧双滚动条 + 子页误显

### 根因

- **章轨** `#pyquy-ink-rail`（研墨切章）与 **`scrollBrush`**（挂 `document.body`）叠在左侧
- **`ladderGuide`** 装饰竖线第三条
- `bindScrollBrush` 切路由不清理 → 子页/无滚动页仍残留

### 修复

- 删除 `bindScrollBrush` 及调用；路由 `dispatch` 清理残留 `.c-pyquy-scrollBrush`
- 移除 `chapterShell` 内 `ladderGuide` DOM

## 6. 激进性能 · `PERF_AGGRESSIVE = true`

### CSS

- 背景：仅 `#pyquy-ambient` 静态渐变（去掉 mesh/orb/grain/fiber DOM）
- 列表/卡片：**实色背景**，全局去 `backdrop-filter`
- 关章轨/compose/inkstone 等**无限动画**；切章 keyframes 去 `blur`
- 关 `chapterParallax`、全局 ripple/pushInk、Welcome canvas 显示

### JS

- `inkFxReduced()`：aggressive 时返回 true（装饰特效短路；`playPushInk` 仍立即 `cb()` 保证导航）
- `bindInkListReveal`：perf 下直接 `opacity:1`，避免 IO 暂停导致列表不可见
- `bindChapterParallax`：空实现
- Welcome：`paintInkStain` / trail 关闭；scroll 用 rAF 节流；墨滴位置仍随滚动

### 注意（与上篇会话衔接）

Perf 扁平化后须保留 **`.is-selected` / `.is-stamped`** 例外（见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Quiloo/cursor-ios-batch-Quiloo-demo-mock与选中态对比度-20260709]]）。

## 验收点

| 场景 | 预期 |
|------|------|
| `#/paths/kaishu` stepIndex=1 | 停在第 3 张 Timed sets + 下方详情 |
| `#/drills/new?styleId=kaishu` | 直接 Step 2，书体锁定 |
| `#/store` | 无底部 Add Ink；砚台结构正常 |
| Script Ladder / 子页 | 左侧仅章轨，无第二条 scrollBrush |
| 滚动/切章 | 明显比 P1–P5 特效期更顺 |

## 未改

- Swift / Bridge / `PyquyShellConfig` dev LAN
- Git commit（用户未要求）
- 路由 `innerHTML` 全量重绘（后续可继续做局部更新）

## 关联

- [[2_领域/cursor-ios-batch-流水线/h5-perf-aggressive-wkwebview-pitfalls-20260709]]
- [[2_领域/cursor-ios-batch-流水线/h5-overlay-router-stack-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Quiloo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
