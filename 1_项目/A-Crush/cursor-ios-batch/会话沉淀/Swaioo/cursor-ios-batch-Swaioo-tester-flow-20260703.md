# Swaioo Phase 7 Main Tool Flow widget test

| 项 | 结论 |
|----|------|
| Harness | `test/flutter_test_config.dart` 关 `GoogleFonts` CDN；`test/helpers/swuva_test_harness.dart` mock：`path_provider` / `image_picker` / `record` / `permission_handler` / `gal`（`GalPlatform` + channel）/ `in_app_purchase`；prefs **`welcomeAccepted: true`**、`free_remaining_v1: 3`。 |
| 启动 | 手动 `SwuvaWalletuvGate` + `SwuvaRoutineuvStore.swuvaLoaduv` 后 `pumpWidget(SwuvaAppRoot(...))` + **`swuvaPumpMs(1900)`** 过 Splash **1800ms**；绑定 `SwuvaPurchaseuvService.swuvaBinduvWallet`。 |
| 动画 | **勿**调已移除的 `disableAnimations()`；固定 `swuvaPumpMs(600)` / `swuvaSettleBounded`。 |
| **RhythmPack 空态挡 grid** | `swuvaSaveduvCount == 0` 时 `SliverFillRemaining` coach 空态 **替换** pack grid（非叠加）；Main Tool Flow 要求点 **Beginner** 后点 **Morning Fan Starter** 会 **Found 0** — 程序员应改为 tier 过滤后仍展示 grid，或 coach 仅当 `tier == All` 时出现。 |
| 导出 | Export Preview **`Future.delayed(280ms)`** 后 card ready → **`swuvaPumpMs(400)`** 再断言；`Save to Photos` 后 **`swuvaPumpMs(1200)`** 等 `RepaintBoundary.toImage` + mock `gal`；免费档 **3→2**。 |
| 阵型照 | **Add Formation Photo** → mock camera granted → capture 层 **`Icons.photo_camera` `.last`** shutter → mock `pickImage` 回路径。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
