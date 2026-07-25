# Fanioo Phase 7 Main Tool Flow widget test

| 项 | 结论 |
|----|------|
| Harness | `test/flutter_test_config.dart` 关 `GoogleFonts` CDN；`test/helpers/rtfam_test_harness.dart` 用 MethodChannel mock：`path_provider` / `image_picker` / `com.llfbandit.record/messages` / `permission_handler` / `gal` / `in_app_purchase`；相机用 **extend `CameraPlatform`**（dev_dep `camera_platform_interface`）并在 `initializeCamera` 发 `CameraInitializedEvent`。 |
| 冷启动 | prefs 预置 `welcomeAccepted: true`；Splash **1.5s** → `rtfamPumpMs(1600)` 再断言 `QUIET RUNWAY.`。 |
| 动画 | **勿**调已移除的 `disableAnimations()`；固定 `pump` + `rtfamPumpMs(600)`。 |
| 表单 | Countdown sheet 用 **`find.bySemanticsLabel('Event label'/'Days'/…)`**，避免与 Compose 层 TextField 索引冲突。 |
| 录音 | record mock 在 `start` 写 **≥512B** 文件，否则 Voice Note Save 失败。 |
| 导出 | mock `gal` 的 `putImageBytes` + photos 权限 granted；断言 free tier `3→2` 与 Vaultline `STREET` 分组。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
