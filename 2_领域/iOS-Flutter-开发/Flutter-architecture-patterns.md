# Flutter 架构模式（cursor-ios-batch 跨项目）

> 87-0701-0703 批次七包 + Paiooi 提炼。单包实现细节见 `1_项目/A-Crush/cursor-ios-batch/_sessions/<项目>/`；本文仅保留跨栈可复用分层与门禁。

---

## 状态管理分层（各包同构、库不同）

| 栈 | 模式 | 目录约定 | 绑定 |
|----|------|----------|------|
| Provider | MVC | models · `ChangeNotifier` store · views · shell/flow | `ChangeNotifierProvider` |
| GetX | VIPER | Presenter · Interactor · View · Router | `Obx` / `Get.put` |
| MobX | MVVM | `Observable` store · models · views | `Observer` + `runInAction` |
| MVP+SetState | Presenter 跨路由 scope | View `setState` | `AppScope.rewrap()` |
| Redux+MVP | core Redux + surface Presenter | middleware + presenter | `dispatch` |

| 项 | 说明 |
|----|------|
| **现象** | 业务逻辑散落 View；Push 子页丢失 store/presenter |
| **根因** | 未按批次约定拆 model/store/view/shell；`MaterialPageRoute` 不继承上层 scope |
| **修复** | 固定目录前缀；push 页用 **`AppScope.rewrap(context, child)`**（MVP）或 GetX DI；View 仅读 store，不直接碰 prefs |
| **案例** | Nailoo MVC · Bakioo/Wardio GetX · Ordiio MobX · Fanioo MVP · Paiooi Redux（2026-07-03–04） |

---

## MobX：runInAction 内禁止 await

| 项 | 说明 |
|----|------|
| **现象** | store 状态竞态；gesture test 抛 `_state.isWithinBatch` |
| **根因** | 在 `runInAction` 内 `await`；UI tap 改 observable 未包 `runInAction` |
| **修复** | 先 `await` 再 `runInAction` 赋值；所有 UI 触发的 observable 变更必须 `runInAction` |
| **案例** | Ordiio `programmer-mobx-mvvm` · `programmer-fix`（2026-07-03） |

---

## MobX：ObservableList 内 plain 对象字段变更不刷新 UI

| 项 | 说明 |
|----|------|
| **现象** | `Observer` 已包裹页面，点击 toggle（如收藏星标）数据已持久化，UI 需退出重进才变 |
| **根因** | Model 字段为 plain 类型；`runInAction` 原地改 `list[i].field` 不触发 `ObservableList` 写通知 |
| **修复** | 变更后用 `toMap`/`fromMap` 或 copy 生成新实例，`maoraTips[idx] = newRecord`；或字段改为 `@observable` Store 类 |
| **案例** | Ordiio Tip Detail `maoraToggleFavorite`（2026-07-06） |

---

## Skinoo：MVC + Bloc + feature_mod_wrap

| 项 | 说明 |
|----|------|
| **现象** | Bloc 类散落独立 `bloc/` 目录，与 CSV 架构维度冲突 |
| **根因** | 把 MVC 与 Bloc 当成互斥目录语义 |
| **修复** | Bloc 放 **`architectureFolders.controllers`** 不透明目录；业务根 `lib/{prefix}_{pubspec}/`；每角色外包 `{prefix}_mod_{role}/`；`{prefix}_skin/` 仅 theme/共用 widget |
| **案例** | Skinoo `mvc-bloc-feature-mod-wrap-20260703`（2026-07-03） |

---

## 视觉锁 navigationPattern 优先于 PM 功能文档

| 项 | 说明 |
|----|------|
| **现象** | 实现 bottom nav，但视觉锁要求 drawer / side rail / PageView+dot |
| **根因** | Programmer 以 PM 功能文档为准，未读 `本包视觉锁.json` |
| **修复** | **`navigationPattern` 以视觉锁为准**；PM tab 名/icon 映射到 pager/segment/drawer/5-slot；Material 图标映射到对应分区 |
| **案例** | Wardio drawer · Paiooi side rail 72pt · Bakioo PageView+dot（2026-07-03–04） |

---

## GlobalBackground 一次铺底 + push 透明 Scaffold

| 项 | 说明 |
|----|------|
| **现象** | Push 子页黑屏或背景断层 |
| **根因** | 子页 Scaffold 不透明或未复用全局背景栈 |
| **修复** | Shell `GlobalBackground` = surface + grain + hero；统一 `pageRoute()` 包装 push 页；子页 **`backgroundColor: Colors.transparent`** |
| **案例** | Nailoo · Wardio · Bakioo · Fanioo · Ordiio · Paiooi（2026-07-03–04） |

---

## Shell FAB 必须在单一 Scaffold

| 项 | 说明 |
|----|------|
| **现象** | FAB 重复、错位或与 Tab 动画冲突 |
| **根因** | FAB 嵌在 Tab 子页 / PageView 子树内 Stack |
| **修复** | 单一 Shell `Scaffold` 同时持有 `body` + `bottomNavigationBar`/`PageView` + `floatingActionButton` |
| **案例** | Nailoo · Wardio · Bakioo · Ordiio · Fanioo（2026-07-03） |

---

## lib-first 资产 + 禁引 assetSlots 占位

| 项 | 说明 |
|----|------|
| **现象** | Analyze/runtime 引用不存在路径；占位图进包 |
| **根因** | 用 layout `assetSlots` 而非视觉锁 `assetBrief` |
| **修复** | 仅以 lib 引用 + 视觉锁 PNG 为准；`assetSlots` tab_scene/welcome 占位 **不引用**；必要时 `errorBuilder` 兜底 |
| **案例** | Nailoo · Wardio · Bakioo · Ordiio · Paiooi · Fanioo（2026-07-03–04） |

---

## flutter analyze 门禁（批次 grep 自检）

| 项 | 说明 |
|----|------|
| **现象** | 合批前残留 compile error |
| **根因** | Sliver/API 误用；barrel export 可见性；混淆前缀 widget 参数名不一致 |
| **修复** | `flutter pub get` + `flutter analyze` → 0 error；常见 4 类：<br>① `SliverChildListDelegate` 内误写 `child:` → `SliverToBoxAdapter`<br>② `CustomScrollView(padding:)` 非法 → 各 sliver 外包 `SliverPadding`<br>③ barrel 仅 `export` 不自可见 → 同文件再 `import`<br>④ 混淆前缀 widget 参数名（如 `swuvaChild` 非 `child`） |
| **案例** | Swaioo `programmer-analyze-fix` · Wardio · Bakioo · Paiooi（2026-07-03–04） |

---

## SnackBar 遮挡跨页 Primary CTA

| 项 | 说明 |
|----|------|
| **现象** | widget test / 真机 tap Save/Export CTA hit test 命中 SnackBar |
| **根因** | 上一页 `ScaffoldMessenger` 仍显示 success SnackBar；push 后叠在底部 CTA 上 |
| **修复** | 全局 `scaffoldMessengerKey`；push 前或目标页 `initState` 调 **`clearSnackBars()`** |
| **案例** | Wardio `programmer-snackbar-export` · Skinoo · Ordiio `programmer-fix`（2026-07-03） |

---

## Export VM Test：RepaintBoundary.toImage bypass

| 项 | 说明 |
|----|------|
| **现象** | widget test 中 raster capture 挂起或失败 |
| **根因** | VM 无完整 GPU pipeline；`toByteData` 常不返回 |
| **修复** | test harness 设 bypass flag → stub `Gal.putImageBytes`；真机仍走 full capture（`pixelRatio: 3`）；Save CTA 移到卡片上方或 `scrollUntilVisible` |
| **案例** | Bakioo · Skinoo · Ordiio · Wardio `programmer-fix`（2026-07-03） |

---

## Demo mock vault 异构（Documents vs prefs JSON）

| 项 | 说明 |
|----|------|
| **现象** | import 后 prefs 有键但列表空；或 audit 路径报错 |
| **根因** | 各包 vault 不同：**Documents 文件** vs **prefs `{{FILE:json}}` 串**；盲目复制 Runioy manifest 到 Inkloo 类包 |
| **修复** | 先读 app `load/save` 实现再写 manifest；Documents 包验 **`Documents/*.json`** 不只 plutil；`audit_demo_mock.py` 传 **Flutter 工程根** 非 `demo_mock/` 子目录 |
| **案例** | Inkloo Documents · Runioy prefs · Braoio `gather_ledger_v1`（2026-07-01–02） |

## Demo mock 运维 checklist

| 项 | 说明 |
|----|------|
| **现象** | import 看似成功但 UI 空；冷启动后数据不对 |
| **根因** | 未 `generate_media`；Hot Restart 代替冷启动；Documents vault 只查 plist |
| **修复** | `generate_media` → `clear` → `import` → **模拟器图标冷启动**；字段对齐 `fromJson` |
| **案例** | Inkloo · Runioy · Braoio · Bakioo · Skinoo · Wardio demo-mock sessions（2026-07-01–03） |

## Demo mock seed 须 mirror 持久化语义

| 项 | 说明 |
|----|------|
| **现象** | import 成功但 Filter/Compose 异常；重复行 |
| **根因** | mock JSON 违反 app upsert 规则（如 Braoio 一 tutorial 一行） |
| **修复** | seed 字段对齐 entity `fromJson`；Braoio **一 `tutorialId` 一行**；Inkloo `copy[].to` 对齐 Documents 文件名 |
| **案例** | Braoio A面索引 · Inkloo demo_mock · Runioy drill_album（2026-07-01–02） |

---

## 关联

- Widget test 配套：`2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls.md`
- 视觉锁导航：`2_领域/cursor-ios-batch-流水线/cursor-ios-batch-视觉蓝图深度模板-v2.md` §PM↔Designer Nav Fusion
- 单包会话： `1_项目/A-Crush/cursor-ios-batch/_sessions/<项目>/`

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
