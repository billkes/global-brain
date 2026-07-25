# Bakioo Phase 7 Main Tool Flow — Iteration 2

| 项 | 结论 |
|----|------|
| Iter1 根因 | `KaibuSlantKabCardiu` 在 `SliverList` 内 `IntrinsicHeight`+`Row(stretch)` → `h=Infinity` → 存盘后 Heatshelf 行不渲染 → `Sunday Sourdough` Found 0；另 `google_fonts` CDN 关仍调 `GoogleFonts.*`、export `toByteData` 挂起（见 `cursor-ios-batch-Bakioo-programmer-fix-20260703.md`）。 |
| Iter2 Tester | **仅 Phase 7**：Programmer 已修 lib 后，现有 `test/flows/main_tool_flow_test.dart` + `kaibu_test_harness.dart` **无需改动**；pipeline 只跑 `test/flows/`。 |
| Harness 清单 | `flutter_test_config.dart` 关 CDN；mock prefs/path/image_picker/permission/gal/IAP/`CameraPlatform`/`RecordPlatform`/`GalPlatform`；Splash `kaibuPumpMs(1600)`；固定 pump 勿 `pumpAndSettle` / 勿 `disableAnimations()`。 |
| Flow 断言链 | Welcome 跳过 → FAB 建 `Sunday Sourdough` → Detail 图标进 Prep/Daily/Session → Weekend Plan export `3→2` + SnackBar `Weekend plan saved to Photos`。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
