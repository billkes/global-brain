# Bakioo Tab1/Tab2 顶部安全区（2026-07-03）

| 项 | 结论 |
|----|------|
| **现象** | Heatshelf（Tab1）标题/筛选 chip 顶到状态栏；Crumbvault（Tab2）虽有 AppBar 但 Shell 未按视觉蓝图包顶距 |
| **根因** | `KaibuTabKabShelliu` 的 `PageView` 无 `SafeArea(top)`；Heatshelf 用 `CustomScrollView` 自绘标题无 AppBar |
| **修复** | ① Shell `body: SafeArea(top: true, bottom: false, child: PageView(...))`（对齐 `视觉蓝图.md` Navigation Pattern）<br>② Heatshelf 补透明 AppBar + `Build Weekend Plan` action + 底部分割线，删 sliver 重复标题<br>③ Crumbvault AppBar 补 `surfaceTintColor: transparent` + 底部分割线 |
| **勿** | 只给 Heatshelf 手算 `MediaQuery.padding.top` 而 Shell 仍满屏 |
| **文件** | `kaibu_tab_kab_shell.dart` · `kaibu_heatshelf_kab_hub.dart` · `kaibu_crumbvault_kab_hub.dart` |
| **验收** | `flutter test test/flows/main_tool_flow_test.dart` pass |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
