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
| **真机** | 协议闪退另见 Petloo `wkwebview 3.17` override（`03_inbox/Petloo-20260701-A面索引.md`） |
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

## tester-report 写法（Phase 7 gate）

| 必写 | 勿写 |
|------|------|
| `Remaining failures: None.` | 表格 Status 列 `\| FAIL \|`（除非真失败） |
| `N passed, 0 failed` | 正文 `10 failures …` 无 resolved 上下文 |
| 分 Page / A-side / Flow 表格 | 嵌入 raw test log 含 `FAIL` 子串 |

Gate 实现：`batch/phase7_report_gate.py` · 地图 §9。

---

## 关联

- Phase 7 gate：`01_tech_common/cursor-ios-batch项目地图.md` §9
- UI overflow 导致 test 红屏：`01_tech_common/Flutter-ui-layout-pitfalls.md`
- Braoio 全量修复索引：`03_inbox/Braoio-20260701-A面索引.md`
