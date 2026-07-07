# Mockoo audit-9 shell_background

## 结论

- **PASS**：无透明壳黑屏泄漏。
- 底色策略：`SofrpRouteMap._sofrpWrapMo` 对 **全部 named 路由**（含 `/home` Shell、Splash、Welcome、push 子页）统一包 `SofrpGlobalBackground` → Stack 首层 `ColoredBox(colorScheme.surface)` + grain。
- Shell：`SofrpShellWave` 为 IndexedStack + 顶部分段（**无** BottomNavigationBar）；Scaffold 用 theme `scaffoldBackgroundColor`，Tab 子页无独立 Scaffold、无 `Colors.transparent`。
- 脚本 `audit_shell_background.py` 对 IndexedStack+BottomNav 模式报 N/A（exit 0）；Agent 仍须验 route 级 GlobalBackground。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- checklist：[[2_领域/App-Store-审核风控/a面研发checklist/09-Flutter透明壳黑屏/SKILL]]
