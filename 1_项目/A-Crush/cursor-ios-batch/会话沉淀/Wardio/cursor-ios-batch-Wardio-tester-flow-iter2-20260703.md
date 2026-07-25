# Wardio Phase 7 Main Tool Flow — Iteration 2

| 项 | 结论 |
|----|------|
| Iter1 根因链 | `GoogleFonts` CDN 被关但 `WrduiThemeuiHub.wrduiUseSystemFontsui` 未开 → 主题仍调 `GoogleFonts.*` → 布局异常 → Splash 后找不到 `BlendDesk`；另 **Save Look** SnackBar 遮挡 **Save to Photos**（Programmer 已在 export preview `initState` 调 `wrduiClearSnackui()`）。 |
| Harness 必做 | `test/flutter_test_config.dart` 关 CDN；`wrduiInitTestHarness()` 内 **`WrduiThemeuiHub.wrduiUseSystemFontsui = true`** 再 `pumpWidget`；mock prefs/path/image_picker/permission/gal/IAP/record + **`CameraPlatform` fake**。 |
| Flow 断言 | Summer 筛选 + Summer/Brunch/Pastel → Harmony **92**（含 filter+season 对齐 +8）；`wrduiTapText(.last)` 点 **Save to Photos**；free tier `3→2`；回 BlendDesk 见 `1 looks for Summer` / `92.0`。 |
| 清理 | `test/flows/` 仅保留 **`main_tool_flow_test.dart`**；勿留 debug 用例。 |
| Iter2 验证 | 本地 `flutter test test/flows/main_tool_flow_test.dart` 绿；pipeline 仍只跑 `test/flows/`。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
