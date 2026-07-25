# 提纯报告 · h5_shell 三包横向（Pawioo / Naiioo / Stoioo）

> 2026-07-08 · `/hukess-purify` · 扫描 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/{Pawioo,Naiioo,Stoioo}/` 共 **105** 篇会话

## 扫描范围

| 包 | 会话数 | 类型 | 归档索引 |
|----|--------|------|----------|
| Pawioo | 34 | h5_shell 试点 | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]] |
| Naiioo | 37 | h5_shell | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]] |
| Stoioo | 34 | h5_shell | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]] |

## 判断说明

多数主题已在 20260707–202608 会话沉淀中**逐条反哺** `2_领域/cursor-ios-batch-流水线/`（deflavor · safe-area · export-canvas · shell 启动 · demo_mock SKILL 等）。本次提纯聚焦 **三包共有、门槛达标、尚未成条** 的 3 簇。

门槛：≥2 包 · 可脱敏 · 有明确 fix ✅

## 写入结果

| # | 主题簇 | 目标文件 | 动作 |
|---|--------|----------|------|
| 1 | Create Session 成功后 replace 回列表/来源页 | [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]] §8 | **新增** |
| 2 | parseRoute 禁止写 location.hash · overlay 关层 | [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]] §9 + [[h5-overlay-router-stack-20260707]] | **新增 + 补案例** |
| 3 | 内购成功后底层页余额刷新（refreshView vs Portal dispatch） | [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §5 | **补三包案例** |

## 未写入（已覆盖或单包）

| 主题 | 原因 |
|------|------|
| safe-area 注入时序 | 已有 [[h5-shell-启动闪屏时序-pitfalls-20260707]] · [[h5-webview-safe-area与内购滚动-pitfalls-20260707]] §1 |
| skeleton 两阶段 850ms | 已有 §8–§9 · component_kit |
| demo_mock h5 localStorage | 已有 [[a面研发checklist/05-Flutter演示mock/SKILL]] Pawioo/Naiioo/Stoioo 三节 |
| Export canvas 分层 | 已有 [[h5-export-frame-canvas-pitfalls-20260707]] 三包参考 |
| IAP Dart 查表发币 + dedupe | 已有 §12 · Stoioo 主案例 |
| 语音 Play/Record Bridge | 已有 [[h5-deflavor-interaction-pitfalls-20260707]] §14–§15 |

## 主题 1 摘要（§8 Create Session）

| 项 | 说明 |
|----|------|
| **现象** | Create 后进详情或列表不刷新 |
| **根因** | `doCreate` 硬编码 detail 路由；或仅 `history.back()` |
| **修复** | Stoioo：`navigate('#/sessions', true)`；Naiioo：`_sessionNewReturn` + replace 回来源 hash |
| **案例** | Naiioo [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-CreateSession返回来源页刷新-20260708]] · Stoioo [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-CreateSession后回列表刷新-20260708]] |

## 主题 2 摘要（§9 历史栈污染）

| 项 | 说明 |
|----|------|
| **现象** | 返回时 Legal/Privacy 弹层复现 |
| **根因** | `parseRouteFromHash` 临时改 `location.hash` |
| **修复** | 纯解析 + `closeOverlay()` + `routeToHash(replace)` |
| **案例** | Naiioo [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-隐私弹窗历史栈修复-20260708]] · Pawioo overlay 栈 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-overlay遮罩与路由栈-20260707]] |

## 主题 3 摘要（§5 内购刷新）

| 项 | 说明 |
|----|------|
| **现象** | 购买成功底层页金币/余额不更新，或 Store 页滚回顶 |
| **根因** | 无 refresh；或不当 full dispatch |
| **修复** | 内联 Store：`refreshView` 保 scrollTop；Portal Store：关层后 `dispatch()` |
| **案例** | Pawioo · Stoioo · Naiioo 见 §5 案例行 |

## 图谱维护

- [x] 目标 pitfalls 文末 `## 导航` 已存在
- [x] [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]] 已链 h5-hash-router
- [x] 本报告已入 [[3_资源/MOC-资源]]

## 导航

- [[3_资源/MOC-资源]]
- [[00_meta/提纯节奏]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
