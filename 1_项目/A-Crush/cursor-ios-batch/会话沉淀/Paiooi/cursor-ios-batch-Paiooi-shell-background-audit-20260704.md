# Paiooi audit-9 shell_background（2026-07-04）

- `audit_shell_background.py` 仅匹配 **IndexedStack + BottomNavigationBar/NavigationBar**，Paiooi 为 **side-rail + IndexedStack**，脚本输出 N/A；须 Agent 人工验。
- 通过条件：`PiaiiTabShelliiLayer` 根包 `PiaiiGlobaliiBackground`（`ColoredBox(surface)` + pattern/grain）；Tab 内 `Scaffold(backgroundColor: Colors.transparent)`。
- push / named 子页统一 `PiaiiNaviiCoordinator.piaiiPageiiRoute` → 同 GlobalBackground；Welcome/Splash 亦经 route wrapper 或自有 gradient，无裸透明壳透出黑底。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
