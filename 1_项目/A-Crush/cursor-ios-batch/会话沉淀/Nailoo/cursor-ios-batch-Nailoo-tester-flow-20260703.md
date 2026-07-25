# Nailoo Phase 7 Main Tool Flow widget test

| 项 | 结论 |
|----|------|
| Harness | `test/flutter_test_config.dart` 关 `GoogleFonts` CDN；`test/helpers/nauji_test_harness.dart` mock：`PathProviderPlatform` + channel / `image_picker` / `record` / `permission_handler` / `gal`（`GalPlatform` + channel）/ `in_app_purchase`；prefs **`welcomeAccepted: true`**、`free_remaining_v1: 3`、`coin_balance`。 |
| 启动 | `pumpWidget(NaujiNailooApp())` + **`naujiPumpMs(1900)`** 过 Splash **1800ms**；Provider `NaujiWalletujStore.naujiBootujLoad` 由 BootGate 触发。 |
| 动画 | **勿**调已移除的 `disableAnimations()`；固定 `naujiPumpMs(600)` / `naujiSettleBounded`。 |
| Clipboard | flow 内 **`Clipboard.setData`** 再 tap **Paste Product Note**；断言 SnackBar **Pasted from clipboard**。 |
| 导出 | Share / Prep Preview **`Future.delayed(200ms)`** 后 card ready → export 前 **`naujiPumpMs(400)`**；`Save to Photos` 后 **`naujiPumpMs(1200)`** 等 `RepaintBoundary.toImage` + mock `gal`；免费档 **3→2→1**（Share 再 Prep）。 |
| Tab | 底栏 **Bloom** 用 **`find.text('Bloom').last`**；Bloom 区段头 **`French · 1`**。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
