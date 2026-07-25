# Skinoo Programmer Phase 7 fix（2026-07-03）

| 项 | 结论 |
|----|------|
| **google_fonts + VM test** | `allowRuntimeFetching=false` 时 theme 须像 Bakioo 一样回退 seed `TextTheme`，勿在 VM 拉 RobotoSlab/SourceSans3 |
| **Splash 计时** | Boot gate 勿先 `CircularProgressIndicator` 再 splash——会吃掉测试里 2200ms 预算；splash 立即显示 + 导航前 await bloc loaded |
| **pump 帧** | `pump(Duration)` 触发 delayed 导航后须再 `pump()` 一帧，否则 Welcome 子树未 mount |
| **Bottom sheet controller** | 禁止 `showModalBottomSheet(...).whenComplete(dispose)`；改 StatefulWidget sheet，`dispose()` 在 State |
| **SnackBar** | 子 route / modal 内 `ScaffoldMessenger.of(context)` 测试 Found 0 → `MaterialApp.scaffoldMessengerKey` + `clearSnackBars` 于跨页 CTA 前 |
| **Export 屏外 CTA** | 360×480 `RepaintBoundary` 卡片 + 底部 Wrap 在 800×600 测试视窗下 Save/Polish **hit test 在屏外**；工具栏移到卡片上方或 test `scrollUntilVisible` |
| **RepaintBoundary VM** | `toImage` 在 widget test 易失败；harness 设 `iksBypassRasterSaveMe` 走 `Gal.putImageBytes` stub（Wardio `Get.testMode` 同类） |
| **Polish VM** | 同 flag 可跳过 confirm dialog，真机仍走 `iksShowConfirmDialogMe` |
| **案例** | Skinoo `main_tool_flow_test.dart` 1/1 green |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
