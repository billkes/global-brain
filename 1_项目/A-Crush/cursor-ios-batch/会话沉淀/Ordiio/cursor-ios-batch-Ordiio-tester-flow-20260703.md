# Ordiio Phase 7 Main Tool Flow widget test

| 项 | 结论 |
|----|------|
| Harness | `test/flutter_test_config.dart` 关 `GoogleFonts` CDN；`test/helpers/maora_test_harness.dart` mock：`path_provider` / `image_picker`（Map `path`）/ `record` / `permission_handler` / `gal`（`GalPlatform` final class + channel）/ `in_app_purchase`；prefs **`welcomeAccepted: true`**、`free_remaining_v1: 3`、`coin_balance`（非 `_v1`）。 |
| 启动 | Splash **1600ms** → `maoraPumpMs(1800)`；MobX 单例 `MaoraHandbookStore.maoraInit()` 由 BootGate 触发，勿另起 runApp。 |
| 动画 | **勿**调已移除的 `disableAnimations()`；固定 `pump` + `maoraPumpMs(600)`。 |
| 分段 pill | Remix 页 **Weekly** 出现两次（Refresh Frequency + Session cadence）→ cadence 用 **`find.text('Weekly').last`**。 |
| Habit Fit | Weekly + Refresh + habit note + kitchen zone → 实算 **87**（非文档 78）；断言 `Kitchen · Fit 87`。 |
| 导航栈 | ZoneAtlas → Browser → Remix → Export Preview → **`pageBack` ×3** 回 Tab（文档写 twice 与栈深不符）。 |
| Export | Preview `_maoraReady` 200ms 后 `RepaintBoundary.toImage`；`Save to Photos` 后 **`pump(1200ms)`** 断言 SnackBar 与 **`Free exports remaining: 3→2`**。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
