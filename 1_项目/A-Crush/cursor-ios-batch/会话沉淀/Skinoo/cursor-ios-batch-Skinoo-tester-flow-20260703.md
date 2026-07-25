# Skinoo Phase 7 Main Tool Flow widget test

| 项 | 结论 |
|----|------|
| Harness | `test/flutter_test_config.dart` 关 `GoogleFonts` CDN；`test/helpers/ikbsy_test_harness.dart` mock：`path_provider` / `image_picker` / `record`（`com.llfbandit.record/messages`）/ `permission_handler` / `gal`（`GalPlatform` + channel）/ `in_app_purchase`；prefs 键 **`coin_balance_v1`**（非 `coin_balance`）。 |
| 竖滚 helper | **`iksPrimaryVerticalScrollMe()`** — 优先 `CustomScrollView` descendant `Scrollable`；Glowplan 精修后须 **`scrollUntilVisible`** 再 tap folder / Set Goal / Export |
| Bloc 启动 | `main()` 为 async；flow 用 harness **`ikbsyBuildFlowTestApp()`** 预建 `MultiBlocProvider` + `iksLoadWalletMe`/`iksLoadAllMe`，再 `pumpWidget`，勿依赖 `runApp` 时序。 |
| Welcome | 不设 `welcomeAccepted`；Splash **1800ms** → `ikbsyPumpMs(2200)`；勾选 **`CupertinoIcons.square`** → **Agree**。 |
| 动画 | **勿**调已移除的 `disableAnimations()`；固定 `pump` + `ikbsyPumpMs(600)`。 |
| Routine Builder | AM/PM 各有一个 **Cleanse** `SwitchListTile`；按文案 tap 会 ambiguous → 循环 **`find.byType(SwitchListTile)`** 全开。 |
| Export | Glowplan **`CustomScrollView`** 末行 Export 需 **`scrollUntilVisible`**；`RepaintBoundary.toImage` + mock `gal` 断言 SnackBar 与 **`Free uses remaining: 3→2→1`**。 |
| Polish | 二次 Confirm（Polish dialog + gate）；先 Polish 再 Save，各耗 1 free tier。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
