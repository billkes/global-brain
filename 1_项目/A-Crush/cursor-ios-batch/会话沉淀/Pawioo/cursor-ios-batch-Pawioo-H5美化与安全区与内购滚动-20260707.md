# Pawioo · H5 全页美化 + 底部安全区 + 内购滚动 + eruda 调试

> 日期：20260707 · 活跃包 · `h5_shell` · 工作区 `output/Pawioo-Flutter/Pawioo/`

## 背景

连续视觉 polish（Settings / Reference / Household / 表单 / 详情 / 内购 / Journal FAB）后，真机反馈：**多页底部按钮贴 home indicator**；内购页 **无法滚动** 且 eruda Console **刷屏** `[Pawioo store-scroll] fit h=817`；用户要求注入 `data/static/debug/eruda.js` 便于 H5 真机调试。

## 问题根因

| 主题 | 根因 |
|------|------|
| 底部安全区 | WKWebView 中 `env(safe-area-inset-*)` 常为 0；Flutter 桥原先只读 `view.padding`（edge-to-edge 下 bottom 为 0），H5 未写入 CSS 变量 |
| 内购无法滚动 | `bindStoreScroll()` 在 `resize` 上反复 `fit()` 写 inline 高度；Eruda 打开触发 resize 循环；内购页单独 `100dvh` + `flex:none` 与通用 flex 滚动冲突 |
| Console 刷屏 | `isStoreScrollDebug()` **默认 true**（`localStorage !== '0'`），每次 `fit()` 调用 `debugStoreScroll()` 全量 dump |
| touch 手势 | 全局 `*:not(input) { touch-action: manipulation }` 特异性高于 `.c-paaow-scroll-body { pan-y }`，部分容器垂直滑动手势被压制 |

## 实施摘要

### 1. 底部安全区（Flutter + H5）

**Flutter** `paaow_dock_ao_mesh.dart`：
- `max(padding, viewPadding) / dpr` 读取真实 inset
- 新增 `pushaoSafeArea()`，页面 `onPageFinished` 后注入 JS 调用 `Paaow.ui.applySafeArea`
- `getDeviceInfo` 回传同源数值

**H5** `paaow_core.js`：
- `applySafeArea()` 写入 `--paaow-safe-*`

**CSS** `paaow_baseline.css`：
- `--paaow-footer-stack: calc(80px + safe-bottom)`
- `.c-paaow-footer-bar` / Tab / FAB / Snack 含 safe-bottom
- 带 footer 的 full 页 scroll-body 预留 footer-stack；无 footer 页预留 `lg + safe-bottom`

**启动** `paaow_entry.htm`：120ms 二次 `getDeviceInfo` 防首帧 metrics 未就绪。

### 2. H5 UI 美化（`paaow_render.js` + `paaow_baseline.css`）

统一卡片/分组/Hero/parallax 风格，覆盖：
- Settings / Reference / Household / 表单（New pet · New Entry · Filter）/ 详情（Ref · Journal · Compare）/ Store / Journal 列表 + FAB
- 内购逻辑修复：`IAP_REGULAR` 首项 productId `311400` → `Settle00`；取消购买不弹 Snack；`loadCatalog` 后 dispatch 刷新 StoreKit 价

### 3. eruda 临时调试

按 [[2_领域/cursor-ios-batch-流水线/h5-eruda-临时调试面板-20260707]]：
- 拷贝 → `assets/paaow_vault/debug/eruda.js`
- `paaow_entry.htm` 业务 script 前 `eruda.init()`
- `pubspec.yaml` 增 `assets/paaow_vault/debug/`
- **提审前必删** 引用 + debug 目录

### 4. 内购滚动修复

- **删除** `bindStoreScroll()` 及 resize 监听
- 内购页 CSS 改回标准：`flex:1; min-height:0; overflow-y:auto`
- `touch-action: manipulation` 仅挂 `html/body`；滚动容器（含 `.c-paaow-store-body`）显式 `pan-y`
- debug 默认关：仅 `localStorage paaow_debug_store === '1'` 或 `Paaow.ui.setStoreScrollDebug(true)` 开启

## 关键文件

| 路径 | 变更 |
|------|------|
| `lib/.../paaow_dock_ao_mesh.dart` | viewPadding + pushaoSafeArea |
| `lib/.../paaow_vault_boot.dart` | onPageFinished 注入 safe area |
| `assets/paaow_vault/paaow_baseline.css` | safe/footer/touch-action/store 布局 |
| `assets/paaow_vault/paaow_panels/paaow_core.js` | applySafeArea · IAP · debug 默认关 |
| `assets/paaow_vault/paaow_panels/paaow_render.js` | 全页 UI helper · 删 bindStoreScroll |
| `assets/paaow_vault/paaow_entry.htm` | eruda · 二次 getDeviceInfo |
| `pubspec.yaml` | debug 资产目录 |

## 验证清单

- [ ] 表单页底部 CTA 不贴 home indicator
- [ ] Coin Store 可纵向滚动至 footer 文案
- [ ] Console 无 `[Pawioo store-scroll] fit` 循环
- [ ] eruda 悬浮钮可用；提审前已移除

## 关联领域笔记

- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-eruda-h5-debug-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
