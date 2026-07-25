# Bakioo Phase 7 Main Tool Flow widget test

| 项 | 结论 |
|----|------|
| Harness | `test/flutter_test_config.dart` 关 `GoogleFonts` CDN；`test/helpers/kaibu_test_harness.dart` mock：`path_provider` / `image_picker`（含 `pickVideo`）/ `record` / `permission_handler` / `gal` / `in_app_purchase`；相机用 **extend `CameraPlatform`**（dev_dep `camera_platform_interface`）。 |
| 冷启动 | prefs 预置 `welcomeAccepted: true`；Splash **1.5s** → `kaibuPumpMs(1600)` 再断言 `Your shelf is waiting`。 |
| 动画 | **勿**调已移除的 `disableAnimations()`；固定 `pump` + `kaibuPumpMs(600)`。 |
| 导航 | Prep Checklist / Log Session 在 Detail **AppBar 图标**（`checklist_outlined` / `note_add_outlined`），非文案按钮。 |
| 录音 | record mock 在 `start` 写 **≥512B** 文件，否则 Save Session 失败。 |
| 导出 | mock `gal` + photos 权限 granted；断言 `Free plan exports remaining: 3→2` 与 SnackBar `Weekend plan saved to Photos`。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
