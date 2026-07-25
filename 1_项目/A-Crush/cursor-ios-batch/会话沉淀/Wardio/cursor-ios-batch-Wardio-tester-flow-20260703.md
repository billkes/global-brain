# Wardio Phase 7 Main Tool Flow widget test

| 项 | 结论 |
|----|------|
| Harness | `test/flutter_test_config.dart` 关 `GoogleFonts` CDN；`test/helpers/wrdui_test_harness.dart` mock：`path_provider` / `image_picker` / `permission_handler` / `gal` / `in_app_purchase` / `record`；相机 **`CameraPlatform` fake**（dev_dep `camera_platform_interface`）。 |
| 冷启动 | prefs 预置 `welcomeAccepted: true`；Splash **2s** → `wrduiPumpMs(2100)` 再断言 `BlendDesk`。 |
| 动画 | **勿**调已移除的 `disableAnimations()`；固定 `pump` + `wrduiPumpMs(600)`。 |
| FAB | Quick Actions 也有 `New Look` → 用 **`find.byType(FloatingActionButton)`** 点 FAB。 |
| 公式 | Summer 筛选 + Summer/Brunch/Pastel → Harmony **92**（非功能文档 82）；Avg 展示 `92.0`。 |
| 导出 | mock `gal` `putImage`；free tier `3→2`；SnackBar `Capsule card saved to Photos`。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
