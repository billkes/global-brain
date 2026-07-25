# Flutter Widget Test 踩坑（跨项目）

> Phase 7 `flutter test` 在 VM 环境的高频挂点与修复模式。实现参考：`batch/phase7_report_gate.py`。

---

## google_fonts 测试挂起

| 项 | 说明 |
|----|------|
| **现象** | 全 suite 卡住或极慢；首个用例后无输出 |
| **根因** | `google_fonts` 默认 **runtime 拉 CDN**；测试环境无网或极慢 |
| **修复** | 根目录 `test/flutter_test_config.dart`：`GoogleFonts.config.allowRuntimeFetching = false` |
| **案例** | Braoio（2026-07-01，30 tests） |

```dart
// test/flutter_test_config.dart
import 'dart:async';
import 'package:google_fonts/google_fonts.dart';

Future<void> testExecutable(Future<void> Function() testMain) async {
  GoogleFonts.config.allowRuntimeFetching = false;
  await testMain();
}
```

---

## pumpAndSettle(Duration) 误用

| 项 | 说明 |
|----|------|
| **现象** | 测试 10 分钟 timeout；或 `pumpAndSettle` 永不返回 |
| **根因** | 把 **`Duration` 当 timeout  positional 参数** 传给 `pumpAndSettle` — 该参数是 **frame 间隔**，不是 cap |
| **修复** | 封装 **`settleBounded(tester, {Duration cap})`**：`pumpAndSettle(100ms, EnginePhase.sendSemanticsUpdate, cap)` + `FlutterError` catch 后 `pump(cap)` |
| **案例** | Braoio `test/helpers/test_helpers.dart`（2026-07-01） |

---

## Legal WebView 在 VM 不可测

| 项 | 说明 |
|----|------|
| **现象** | `WebViewPlatform.instance == null`；或 pigeon 通道 Fatal error |
| **根因** | `flutter test` 无原生 WebView 平台 |
| **修复** | Legal 页测试改为 **URL smoke**：直 pump 带 AppBar 的壳层，断言 `LegalEpyUrls.*` 常量 HTTPS；**勿**在 VM 调 `WebViewController.loadRequest` |
| **真机** | 协议闪退另见 Petloo `wkwebview 3.17` override（`1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-A面索引.md`） |
| **案例** | Braoio / Petloo legal_webview_*_test（2026-07-01） |

---

## Main Tool Flow 勿测长动画链

| 项 | 说明 |
|----|------|
| **现象** | `main_tool_flow_test` 单用例跑满 10 分钟 |
| **根因** | Flow 覆盖 Daily Prompt Copy/Save 等 **多轮 pump + 动画 + SnackBar**；某步 `pumpAndSettle` 等不到 idle |
| **修复** | Flow 缩到 **Welcome → 主路径 → Prep Note 持久化**；Daily Prompt / Gather tab 拆到 **page test** 或删 flow 内重复用例 |
| **案例** | Braoio `main_tool_flow_test.dart`（2026-07-01） |

---

## 直 pump Layer 替代全 App 导航

| 项 | 说明 |
|----|------|
| **现象** | Gather Ledger / Profile 页测试找不到 Tab 文案或 timeout |
| **根因** | 从 `MaterialApp(home: TabShell)` 切 Tab 依赖 MobX/动画；路由栈深 |
| **修复** | `initTestSession` 预置 prefs 后 **直 `pumpWidget(GatherEpyHomeLayer())`**（或等价 Layer） |
| **案例** | Braoio `gather_ledger_home_test.dart`、`profile_settings_test.dart` |

---

## Splash 2s 导航 timer 残留

| 项 | 说明 |
|----|------|
| **现象** | `A Timer is still pending` / 多尺寸循环第二轮找不到 `Runioy` 文案 |
| **根因** | Splash `Future.delayed(2s)` 导航；`runioyExpectPageOnAllPhoneSizes` 切换尺寸 dispose 树时 timer 未 flush |
| **修复** | 单尺寸断言后 **`await tester.pump(Duration(seconds: 3))`** 清 timer；或勿在多尺寸 loop 内 flush 3s 导航 |
| **案例** | Runioy `splash_screen_test.dart`（2026-07-01） |

---

## Bottom sheet 层直 pump（勿 modal 测）

| 项 | 说明 |
|----|------|
| **现象** | `showModalBottomSheet` 后找不到 `Weekly form goal` / sheet overflow |
| **根因** | 测试 overlay context 无 Bloc；或 sheet 在 modal 内 MediaQuery 异常 |
| **修复** | **`RunioyTestApp` + `Scaffold(body: Align(bottomCenter, Layer()))`** 直 pump 层 widget |
| **案例** | Runioy `weekly_goal_setting_sheet_test.dart`、`goal_intensity_filter_sheet_test.dart` |

---

## Coin Store IAP init 勿 pumpAndSettle

| 项 | 说明 |
|----|------|
| **现象** | `pumpAndSettle timed out`；Multiple exceptions |
| **根因** | StoreKit 初始化 / 无限动画；`pumpAndSettle` 等不到 idle |
| **修复** | harness **`faponInfiniteAnimation: true`** + **`pump(fixed Duration)`**；IAP loader 测用手动 `faponEndPurchaseFlow` |
| **案例** | Runioy `coin_store_test.dart`、`iap_loader_test.dart`（2026-07-01） |

---

## CustomScrollView 懒加载 → 内购页找不到 Limited Promo

| 项 | 说明 |
|----|------|
| **现象** | `find.text('Limited Promo')` → **Found 0**；`Coin Store` / `Regular` 仍有 |
| **根因** | 内购页 **`CustomScrollView` + `SliverGrid` / `SliverChildBuilderDelegate`** 屏外 sliver **懒构建**；短 `pump` / `settleBounded` 时 Promo 区子树未 mount |
| **修复 A（推荐）** | 改 **`SingleChildScrollView` + `GridView.count(shrinkWrap, physics: NeverScrollableScrollPhysics())`** — 与 Column 同树 eager 构建 |
| **修复 B** | 保留 sliver：test 内 **`scrollUntilVisible(find.text('Limited Promo'), …)`** 或增大 `cacheExtent` |
| **勿** | 删 `Limited Promo` 断言 — 合规必选分区标题 |
| **对比** | Treloo 同类（内容变高）用 scrollUntilVisible；Braoio 87-0701 选 eager Column 更简单 |
| **Inkloo 账本 + sliver** | Regular **12 行账本**撑高首屏；Promo 在 **`SliverToBoxAdapter` 屏外** → 短 pump 时 `Limited-Time Promo` **Found 0**；test 用 **`scrollUntilVisible`** 或首屏只断言 Regular |
| **案例** | Braoio `bepy_coin_epy_store.dart` + `test/pages/coin_store_test.dart`（2026-07-01）；**Inkloo** `uy_coin_store_view_pj.dart` + `coin_store_test.dart` §promo showcase renders after scroll（2026-07-02） |

---

## Remix / 条件 UI 测前先交互

| 项 | 说明 |
|----|------|
| **现象** | `Found 0 widgets with text "Blend weight"` |
| **根因** | Blend slider 仅 **选中 ≥2 drill** 后渲染 |
| **修复** | 测试先 **tap 两个 CheckboxListTile**，再 assert blend 控件 |
| **案例** | Runioy `remix_workshop_test.dart` |

---

## 首次 push 功能拆分 commit

| 项 | 说明 |
|----|------|
| **现象** | 计划 15 个 commit 实际只有 1 个 |
| **根因** | 首步误用 **`git add -A`** 或未 **`git reset`** 已 stage 的 lib/test/assets |
| **修复** | 每步仅 **`git add <paths…>`**；`commit()` 内勿 `-A`；参考 Petloo/Braoio/Runioy 15 步脚本 |
| **案例** | Runioy-Flutter 首次 push（2026-07-01，HEAD `9ee7897`） |

---

## tester-report 写法（Phase 7 gate）

| 必写 | 勿写 |
|------|------|
| `Remaining failures: None.` | 表格 Status 列 `\| FAIL \|`（除非真失败） |
| `N passed, 0 failed` | 正文 `10 failures …` 无 resolved 上下文 |
| 分 Page / A-side / Flow 表格 | 嵌入 raw test log 含 `FAIL` 子串 |

Gate 实现：`batch/phase7_report_gate.py` · 地图 §9。

---

## Report 假请求 widget test

| 项 | 说明 |
|----|------|
| **场景** | 测 Send/Submit → loading → 成功态（SnackBar+pop **或** 成功页 **或** auto pop 回 Tab） |
| **导航** | 从 Profile/Pace Desk 进 report：先 **`tabIndex = 2`** 再 `pumpWidget(homeRoute)`；**仅测表单页**时可 `runioyPumpPage` / `pumpWidget` 直接挂 `ReportFormLayer` |
| **tap 歧义** | Profile 列表与 AppBar 均有「Report a Concern」→ 用 **`find.text('Report a Concern').last`** 点列表行 |
| **时序断言** | tap 后 **`pump()` 一次** 断言 `CircularProgressIndicator`；再用 **`pump(Duration(milliseconds: 1300))`** 等 mock delay — **勿** `pumpAndSettle`（async 未结束会超时） |
| **成功态 A** | Braoio：再 `pump(800ms)` 后断言已回到 Profile（如 `Coin Store` 可见） |
| **成功态 B** | Runioy：delay 后断言 **`find.text('Report sent')`**（全页成功 Scaffold，OK 才 pop） |
| **负向** | 断言 **`Contact email (optional)` `findsNothing`**（A 面举报页不应再收邮箱） |
| **案例** | Braoio `test/pages/report_concern_form_test.dart`（2026-07-01）· **Runioy 同文件（2026-07-02，+mock 提交流程）** |

---

## 底部 TabBar 遮挡 + IndexedStack 离屏 Scrollable（Swaioo · 2026-07-03）

| 项 | 说明 |
|----|------|
| **现象** | `tap()` missed；或 `swuvaWaitForText timeout` 进不了详情 |
| **根因 1** | 列表卡片中心 Y 落在 **bottomNavigationBar** 命中区（测试视口 ~600px） |
| **根因 2** | **IndexedStack** 保留离屏 Tab；`find Scrollable.first` 滚错列表 |
| **tap** | 卡片用 **上部偏移**（`top + 32`），勿用 `getCenter`；列表区加 **bottom padding ~96** |
| **scroll** | `_swuvaVerticalScrollNear(text)`：从 target 找 **同一 Scaffold** 内 Scrollable |
| **bottomBar 按钮** | `ensureVisible` 优先；勿对 bottomNavigationBar 文案强绑 body `scrollUntilVisible` |
| **InkWell** | 祖先匹配需 **`onTap != null`**；`GestureDetector` 需 **`onTap != null`** 排除滚动手势 |
| **FLUTTER_TEST** | `BackdropFilter` 漏点 → 测试用 `GestureDetector`；相机/导出/ prefs 短路 |
| **案例** | Swaioo `swuva_test_harness.dart` · `main_tool_flow_test.dart`（2026-07-03） |

---

## Tab 切换 widget test（MobX + TabBar 自定义 body）

| 项 | 说明 |
|----|------|
| **场景** | 验证点 Tab 后 body 内容切换，非仅 Tab 指示器 |
| **入口** | `buildTestMaterialApp(initialRoute: homeRoute)` + `waitForShimmerLoad` |
| **tap** | Tab 文案在 AppBar 与 TabBar **重复** → **`find.text('Gather Ledger').last`** 点 TabBar 项 |
| **断言** | Tab0：`Tutorial Packs`；Tab1：`Nothing gathered yet` 且无 Tutorial Packs；Tab3 Profile：`Coin Store` |
| **时序** | 每次 tap 后 **`settleBounded(tester)`**（含 AnimatedSwitcher fade） |
| **案例** | Braoio `test/pages/main_tab_shell_test.dart` **Main Tab Shell switches tabs**（2026-07-01） |

---

## MobX Observer 空包（No observables detected）

| 项 | 说明 |
|----|------|
| **现象** | `flutter test` 控制台 **`No observables detected in the build method of Observer`**；功能仍正常 |
| **根因** | `Observer` 包裹的 `build` **未读取任何 `@observable`**（如 Splash 仅本地 `AnimationController` + 定时导航） |
| **修复** | 去掉多余 **`Observer` / `flutter_mobx` import**；仅在 build 内**真正读 store observable** 处使用（Drawer 余额、Tab body 读 `tabIndex` 等） |
| **勿** | 为「项目用 MobX」在 Splash / 纯静态页习惯性套 Observer |
| **与 Drawer 对比** | Drawer 余额区 **必须** `Observer`；Splash `_navigateNextepy` 读 prefs **不需** Observer |
| **案例** | Braoio `bepy_splash_epy_layer.dart` 去 Observer（2026-07-01）；验证 `splash_screen_test.dart` pass |

---

## Harness disableAnimations 已废弃（Inkloo）

| 项 | 说明 |
|----|------|
| **现象** | `test/helpers/*_harness.dart` 编译失败：`disableAnimations()` 不存在 |
| **根因** | 新版 Flutter `WidgetTester` **无** `disableAnimations()` API |
| **修复** | 删调用；用 **`settleBounded` / 固定 `pump(Duration)`** 替代；Modal 用 **`inklooPumpModalPj`** |
| **案例** | Inkloo `inkloo_test_harness.dart` Wave 0（2026-07-02） |

---

## Modal useRootNavigator + bounded pump（Inkloo）

| 项 | 说明 |
|----|------|
| **现象** | Drill Picker / Habit Log / Shelf Filter 测试 `Found 0` 或 tap 命中错误 overlay |
| **根因** | `showModalBottomSheet` 默认 nested navigator；测试 overlay 与 Tab Shell context 不一致 |
| **修复 A（lib）** | Modal 入口 **`useRootNavigator: true`** |
| **修复 B（test）** | **`inklooPumpModalPj(tester)`** + **`ensureVisible`** 再 tap；大 sheet 用 smoke size 断言 |
| **案例** | Inkloo `uy_modals_pj.dart` + `alphabet_index_drill_picker_sheet_test.dart` 等（2026-07-02） |

---

## Modal 空态 duplicate text → findsOneWidget 失败（Inkloo Drill Picker）

| 项 | 说明 |
|----|------|
| **现象** | `expect(find.text('No drills on this shelf letter yet'), findsOneWidget)` → **Found 2** |
| **根因** | 美化后在 **header 状态条** 与 **center 空态** 复用同一句 copy |
| **修复** | header 空字母用 **不同文案**（如 `Letter Z · empty shelf`）；**仅 center 保留**测试断言句 |
| **案例** | Inkloo `_UyDrillPickerBodyPj` + `alphabet_index_drill_picker_sheet_test.dart`（2026-07-02） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-DrillPicker与填表页精修.md` |

---

## SnackBar root ScaffoldMessenger（Inkloo）

| 项 | 说明 |
|----|------|
| **现象** | Template Fill 保存后 `find.text('Sheet saved')` → **Found 0** |
| **根因** | 子 route `Scaffold` 上 show snackbar；测试 MaterialApp 只看 root messenger |
| **修复** | `uyShowSnackPj` 改 **`ScaffoldMessenger.of(context, rootNavigator: true)`**；测试 **`pump` 加长**（async save） |
| **案例** | Inkloo `uy_ui_helpers_pj.dart` + `template_fill_workspace_test.dart`（2026-07-02） |

---

## Tab 页 CustomScrollView cacheExtent → 断言屏外文案 Found 0（Inkloo）

| 项 | 说明 |
|----|------|
| **现象** | Tab Shell 内 `flutter test`：`find.text('Export Summary')` → **Found 0**；直接 `inklooScaffoldBody(单页)` 可能仍通过 |
| **根因** | PageView 子页 **`CustomScrollView` + 多个 `SliverToBoxAdapter`**：超出 viewport + 默认 **`cacheExtent`** 的 sliver **懒构建**，子树未 mount |
| **修复 A（lib）** | **`CustomScrollView(cacheExtent: 1200)`**（或足够覆盖末 sliver） |
| **修复 B（test）** | 断言前 **`scrollUntilVisible`** / **`ensureVisible`**；或只测 smoke phone size |
| **与 Coin Store 区别** | Coin Store 是 **`SliverChildBuilderDelegate` 真懒加载**；Tab 页是 **`SliverToBoxAdapter` 在 cache 外仍可能不 layout** |
| **案例** | Inkloo Script Tab Export 卡（2026-07-02 UI 精修） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-UI精修.md` |

---

## 二级页 SliverList 屏外字段 Found 0（Inkloo Sheet Detail）

| 项 | 说明 |
|----|------|
| **现象** | `practice_sheet_detail_test.dart`：`find.text('Sheet ID')` → **Found 0**；页面上明明有该 label |
| **根因** | 详情用 **`CustomScrollView` + `SliverList`**：末段 metadata 在 viewport/cache 外时 **子树未 mount**（比 Tab 页 `SliverToBoxAdapter` 更严） |
| **修复 A（lib）** | 字段需被 test 断言时改 **`SingleChildScrollView` + `Column`**（eager 全量子树） |
| **修复 B（test）** | 断言前 **`scrollUntilVisible(find.text('Sheet ID'))`** |
| **连带** | 同页 **Standard** 若 badge + Details 双写 → `findsOneWidget` 失败；Tier **只保留一处** |
| **案例** | Inkloo `uy_sheet_detail_view_pj.dart`（2026-07-02 对话续跑） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-UI精修.md` §测试联动 |

---

## AppBar 标题与底栏 label 重名 → tap 歧义（Inkloo）

| 项 | 说明 |
|----|------|
| **现象** | `tester.tap(find.text('Atelier'))` → **ambiguous** 或 hit 错层 |
| **根因** | UI 精修后 Atelier/Script 等 Tab 子页加 **`AppBar(title: 同名)`**，与 **底栏 label** 重复 |
| **修复（test）** | 切 Tab：**`find.text('Atelier').last`**（底栏通常在 tree 较后） |
| **修复（assert）** | 期望出现次数改 **`findsWidgets`** 而非 `findsOneWidget` |
| **案例** | `main_tab_shell_test.dart` · `atelier_tab_test.dart`（2026-07-02 UI 精修） |

---

## Skinoo donut KPI RichText 与 find.text（87-0703）

| 项 | 说明 |
|----|------|
| **现象** | `expect(find.text('3/7'), findsOneWidget)` → **Found 0** |
| **根因** | `IkbsyProgressIksDonutby` 中心 KPI 拆为 **RichText 多 TextSpan**（完成数 / 总数分色） |
| **修复** | harness **`iksDonutKpiMe(ratio)`** — `RichText.text.toPlainText()` 或 `Text.data` 匹配 |
| **案例** | Skinoo `main_tool_flow_test.dart`（2026-07-03 Glowplan 圆环精修） |

---

## CDN 已关但 theme 仍调 GoogleFonts（87-0703 七包 iter1/iter2）

| 项 | 说明 |
|----|------|
| **现象** | Splash 计时结束后目标页文案 Found 0；Welcome / 主 Tab 空态不出现 |
| **根因** | `flutter_test_config.dart` 已设 `allowRuntimeFetching=false`，但 **theme 层仍直接调 `GoogleFonts.*()`** → VM 缺字体 asset 抛错，树渲染中断 |
| **修复** | **Programmer**：theme 在 `!allowRuntimeFetching \|\| FLUTTER_TEST` 时回退 seed `TextTheme`；**Tester** 勿改 lib，iter2 重跑 flow；harness init 再设 `allowRuntimeFetching=false` |
| **案例** | Bakioo iter2 · Nailoo iter1 · Ordiio iter2 · Skinoo iter2 · Wardio iter2（2026-07-03） |

---

## waitForText 替代盲 pump + expect（87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 固定 1800–2200ms 仍偶发 Found 0；或 pump 过长拖慢 suite |
| **根因** | Splash/boot 时序与固定 delay 不同步 |
| **修复** | `pumpMs(~1900)` + **`waitForText('目标文案')`**；SnackBar 断言同样用 wait；Export 用 **Key** 定位 CTA |
| **案例** | Ordiio iter2 · Skinoo iter2（2026-07-03） |

---

## pumpWidget 后 rebind platform mocks（87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 二次 pump 后字体或 platform mock 失效；export bypass 未重申 |
| **根因** | 树重建覆盖 config；`GalPlatform` / `PathProviderPlatform` 绑定丢失 |
| **修复** | harness 提供 **`rebindPlatformMocks()`**；init 内再设 `allowRuntimeFetching=false` + raster bypass |
| **案例** | Nailoo iter1 · Ordiio iter2 · Skinoo iter2（2026-07-03） |

---

## 录音 mock start 须写 ≥512B 文件（87-0703）

| 项 | 说明 |
|----|------|
| **现象** | Save Session / Voice Note Save 失败 |
| **根因** | 业务校验录音文件过小 |
| **修复** | record platform mock 在 `start` 写入 **≥512 字节**临时文件 |
| **案例** | Bakioo · Fanioo `tester-flow-20260703`（2026-07-03） |

---

## 相机 mock — extend CameraPlatform fake（87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 相机路由挂起或 capture 层无 shutter |
| **根因** | VM 无真实 `CameraPlatform` |
| **修复** | dev_dep `camera_platform_interface`；extend `CameraPlatform`；`initializeCamera` 发 `CameraInitializedEvent`；tap shutter 用 `Icons.photo_camera` **`.last`** |
| **案例** | Bakioo · Fanioo · Wardio `tester-flow-20260703`（2026-07-03） |

---

## Main Tool Flow 导出链 — preview ready + gal pump（87-0703 七包）

| 项 | 说明 |
|----|------|
| **现象** | Preview Save 不可点；`Save to Photos` 后 SnackBar / 免费档断言 Found 0 |
| **根因** | Preview `initState` 用 `Future.delayed(200–280ms)` 后才 layout；`RepaintBoundary.toImage` + mock `gal` 异步 |
| **修复** | 进 Preview 后 **`pumpMs(400+)`** 再 tap Save；Save 后 **`pumpMs(1200)`**；断言 **`Free exports remaining: 3→2`**（或 3→2→1） |
| **案例** | Bakioo · Fanioo · Nailoo · Ordiio · Skinoo · Swaioo · Wardio `tester-flow*.md`（2026-07-03） |

---

## 上一页 SnackBar 遮挡 Export/Save CTA（flow test）

| 项 | 说明 |
|----|------|
| **现象** | `main_tool_flow_test` tap Save to Photos hit test 命中 SnackBar；Found 0 |
| **根因** | 上一动作 success snack 仍显示；push Export Preview 后叠在底部 CTA |
| **修复** | `scaffoldMessengerKey`；push 前或目标页 **`initState` 调 `clearSnackBars()`**；harness `*ClearSnacks()` 在 Export/Save 前先清 |
| **案例** | Wardio `programmer-snackbar-export` · Skinoo · Ordiio iter2（2026-07-03） |

---

## Export VM：Save CTA 屏外 + tall surface

| 项 | 说明 |
|----|------|
| **现象** | Preview Save 不可点 / hit test missed |
| **根因** | 高卡片 + 底部 toolbar 在 800×600 视口外 |
| **修复** | **Save 移到卡片上方**；或 test `scrollUntilVisible` / **`1080×2400` tall surface** |
| **案例** | Skinoo · Ordiio `programmer-fix`（2026-07-03） |

---

## Widget test：Image.file 无效字节挂起

| 项 | 说明 |
|----|------|
| **现象** | 单测跑 60s+ 无结果、exit 1；`Salon Prep Card compose widget` 等卡在 `pump` |
| **根因** | 测试写入 **`List.filled(0xFF)` 伪 JPEG** 后 `Image.file` 解码失败/重试，帧调度不 idle |
| **修复** | 布局测 **不传照片**（走 placeholder）；或 harness 写 **真实最小 JPEG**；勿 `pumpAndSettle` 等解码 |
| **案例** | Nailoo `export_prep_layout_test.dart`（2026-07-06） |

---

## 关联

- Phase 7 gate：`1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` §9
- UI overflow 导致 test 红屏：`2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md`
- Dart 模型 runtime 失败（const 列表）：`2_领域/iOS-Flutter-开发/Flutter-dart-model-pitfalls.md`
- Braoio 全量修复索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-A面索引.md`
- Runioy Phase 7 人工补跑：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260701-A面索引.md`
- Inkloo Phase 7 全绿：`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md`

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
