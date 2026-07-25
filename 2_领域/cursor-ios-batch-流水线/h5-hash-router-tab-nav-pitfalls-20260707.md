# h5_shell hash-router 底部 Tab 历史栈 pitfalls（20260707）

> 来源：Pawioo 纯血 H5 底部 Tab 反复切换导致 `history.back()` 逐 Tab 回退。

## 现象

- 底部 3 Tab 切换 N 次后，系统返回或 AppBar `<` 需按 N 次才离开 Tab 区。
- Tab 根页左上角出现返回按钮（不应存在）。

## 根因

| 点 | 说明 |
|----|------|
| 路由 API | `location.hash = '#/…'` 每次 **push** 历史条目 |
| Tab 绑定 | Tab 按钮用 `data-route` 走通用 `handleRoute`，未区分 Tab 与子页 |
| AppBar | Tab 根页误设 `back: true`，与堆栈行为叠加 |

## 推荐模式（hash-router + functional-render）

1. **Tab 专用入口**：`data-action="tab"` + `data-tab-route`，handler 内 `navigate(route, true)`。
2. **Tab 根集合**：`TAB_ROOTS = ['#/reference', '#/journal', '#/household']` + `isTabRoot(hash)`（query 前 pathname 匹配）。
3. **router.navigate**：`replace == null && isTabRoot(hash)` 时自动 `history.replaceState`；同 hash 仅 `dispatch()`。
4. **Tab 根 render**：拼接 `tabBar` 的页面 **禁止** `appBar(..., { back: true })`。
5. **Tab 内筛选**（如 `#/reference?species=`）：同样 replace，避免 chip 堆栈。
6. **Tab 内多维筛选 query 合并**（Pawioo Reference 20260707）：渲染层可对多个 query 做 AND，但 `handleChip` 若每次只写 `?species=` 或 `?room=` 会**互斥覆盖**另一维。须从 `router.currentParams` 读取现有参数，更新被点维度后拼接完整 query；同 chip 再点可 toggle 清空该维；仍 `navigate(..., true)`。
7. **子页**（detail / edit / settings）：继续 push + `history.back()`。

## 反模式

- Tab 与子页共用 `data-route` + 默认 push
- Tab 根页带返回键
- Gate 用 `data-route="#/journal|#/reference"` 裸 OR 正则（会误匹配 `{ route: '#/journal' }`）
- 多维 chip 筛选 navigate 只写单键 query（丢失其他筛选维）

## 流水线（已并入 20260707）

- `h5_bundle_gate._verify_tab_nav_replace` 软警告（不阻断）
- 单测：`test_tab_nav_replace_warns_when_tabbar_uses_data_route` / `test_tab_nav_replace_passes_when_configured`

## 8. Create Session 成功后须 replace 回列表/来源页（禁默认进详情）

| 项 | 说明 |
|----|------|
| **现象** | 表单页 Create Session 成功后跳 `#/…/:id` 详情；用户期望回到 Ledger / Sessions 列表，且列表不显示新建项 |
| **根因** | `doCreate()` 末尾硬编码 `router.navigate('#/ledger/' + id)` 或 `#/sessions/' + id`；或仅用 `history.back()` 时 WebView 不触发 `hashchange`，DOM 不重绘 |
| **修复 A（回固定 Tab 列表）** | 成功回调 `router.navigate('#/sessions', true)`（Stoioo 模式）；`replace: true` → `dispatch()` → 重读 store |
| **修复 B（回任意来源页）** | 进入 New Session 路由时记录 `_sessionNewReturn = location.hash`；成功后 `router.navigate(backHash, true)` 并清空（Naiioo 模式）；保留 query（`?status=`、`compare?ids=`） |
| **禁止** | 创建成功默认进详情（除非产品明确要求）；仅 `history.back()` 而不 replace 导航 |

**案例**：
- Naiioo `_sessionNewReturn` · Ledger/Insights/Compare 来源 → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-CreateSession返回来源页刷新-20260708]]
- Stoioo New Game Night → `#/sessions` replace → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-CreateSession后回列表刷新-20260708]]

## 9. parseRoute 禁止临时写 location.hash（Legal/Filter 历史栈污染）

| 项 | 说明 |
|----|------|
| **现象** | 子页连续返回时意外再弹 Privacy / Legal overlay；或 overlay 关闭后 `history.back()` 落到幽灵 `#/legal` |
| **根因** | `parseRouteFromHash()` 为解析而 **临时** `location.hash = …` 再还原 → 每次 `navigate('#/legal')` push 1～2 条幽灵历史；overlay 关闭仍走 `history.back()` |
| **修复** | `parseRoute(sourceHash)` **纯函数**，不写 `location.hash`；打开 overlay 时 `_overlayBase.hash = location.hash`；关闭用 `closeOverlay()` + `routeToHash(base, replace)`，禁依赖 back 清栈 |
| **关联** | stacked overlay 渲染见 [[h5-overlay-router-stack-20260707]] |

**案例**：
- Naiioo 隐私弹窗历史栈 → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-隐私弹窗历史栈修复-20260708]]
- Pawioo overlay 叠加 + Tab replace → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-overlay遮罩与路由栈-20260707]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-tab-nav-history-20260707]]

## 10. Tab 切换视觉闪屏（Tabbar 外置 + 禁整页淡出）

| 项 | 说明 |
|----|------|
| **现象** | Tab 切换时整页白闪 / 底栏跟着重绘消失一帧 |
| **根因** | `dispatch()` 全量 `innerHTML` 替换 `#hahv-root`；整页 `is-route-out` opacity 过渡；Tabbar 写在 root 内随路由销毁 |
| **修复** | Tabbar `ensureTabBar()` 挂 `document.body`，`syncTabBar()` 只更新 active + 滑动 indicator；Tab 间仅内容区 `u-hahv-tab-stage--fwd/back` 横滑；子页筛选（如 Paths chip）就地 patch 面板 DOM，勿全页 `dispatch` |
| **动效** | 指示器弹性滑动 + 切换 pulse/pop；`prefers-reduced-motion` 关动画；**每屏 neon pulse 控制在 1–2 个** |
| **禁止** | Tab 根切换用整页 opacity 路由过渡；Tabbar 与 `#root` innerHTML 同生命周期 |

**案例**：Hathoo `hahv_entry.htm`（20260709）→ [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-H5动效与Tabbar-HUD-20260709]]

## 11. Vue Router hash 模式 · Wizard 流程栈 + GSAP 列表透明（Mockoo 20260710）

| 项 | 说明 |
|----|------|
| **现象 A** | 匹配结果页有标题无卡片；或卡片 DOM 存在但全透明 |
| **根因 A** | `gsap.from(cards, { opacity: 0 })` 与路由 transition / 重复 `watch` 触发叠加， tween 中断后 inline `opacity:0` 残留 |
| **修复 A** | `killTweensOf` + `fromTo(..., { opacity: 1 })`；动画前 `gsap.set(cards, { opacity: 1 })` |
| **现象 B** | Wizard 四步 + Results + Gift + Shortlist 全程 push，返回需连按；Tab 切换继续堆栈 |
| **根因 B** | `vue-router` `createWebHashHistory` 下 Tab `router-link` 与子页 `push` 均入栈；Wizard 仅最后一步 `replace` |
| **修复 B** | Wizard 第 2–4 步及出结果 `replace`；流程内跳转（Gift→Shortlist、Save→Tab 根）`replace`；Tab 点击统一 `router.replace(tabRoot)`；跨页传 `history.state.session` 减 IDB 首屏等待 |
| **禁止** | 流程结束仍 `push` 到 Tab 根；列表入场动画无 opacity 终态兜底 |

**案例**：Mockoo Match Studio → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-匹配结果与导航栈-20260710]]

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-tab-nav-history-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Reference筛选双维度合并-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-CreateSession返回来源页刷新-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-CreateSession后回列表刷新-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-隐私弹窗历史栈修复-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-overlay-router-stack-20260707]]
