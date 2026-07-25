# Ordiio Programmer Phase 7 fix（2026-07-03）

| 项 | 结论 |
|----|------|
| **google_fonts + VM** | `allowRuntimeFetching=false` 时 theme 回退 seed `TextTheme`（Bakioo/Skinoo 同款），勿在 VM 拉 Fredoka/Nunito Sans |
| **Boot splash 死锁** | `await Directory.create` / `File.copy` 在 `testWidgets` 会挂；init 改 **`createSync`/`copySync`** |
| **Boot 时序** | Splash **1600ms 后再 `maoraInit()`**（非 init+1600）；`addPostFrameCallback` 启动 boot，测试 `pumpWidget` 后 **`maoraRebindPlatformMocks()`** |
| **path_provider_foundation** | MethodChannel mock 不足；harness 设 **`PathProviderPlatform.instance` fake** 并在每次 pump 前 rebind |
| **MobX UI tap** | Tab/zone pill 改 observable 须 **`runInAction`**，否则 widget test gesture 抛 `_state.isWithinBatch` |
| **image_picker mock** | 新版须返回 **path 字符串**，非 `{path: …}` Map |
| **Export VM** | `RepaintBoundary.toImage` 易失败；**`maoraBypassRasterExport`** + `Gal.putImageBytes` stub；Export Preview **Save to Photos 移到卡片上方** |
| **Flow test 辅助** | **`maoraSetTallPhoneSurface(1080×2400)`**；Session cadence **`Weekly` 用 `.last`**；SnackBar 挡 tap → **`clearSnackBars`** 后再 Export/Save |
| **案例** | Ordiio `main_tool_flow_test.dart` 1/1 green |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
