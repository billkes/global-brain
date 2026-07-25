# Teavoo audit-9 shell_background

## 结论

- **PASS**：主壳无透明 Scaffold 黑屏泄漏。
- `fttez_shell_host.dart` 原用 `FttezWhitelistPrimitives.fttezMeshShell`（内含硬编码底色 ColoredBox），脚本 `audit_shell_background.py` 不认 helper 名，只认 shell 文件文本内的 `ColoredBox(color: Theme.of(context).colorScheme.surface)` 或 `*GlobalBackground`/`*ShellBackground` wrapper。
- 修复：主壳内联 `Stack` 首层 `ColoredBox(colorScheme.surface)` + grain @8–12% + 透明 `Scaffold` + `IndexedStack` + `NavigationBar`（对齐 Temioo `tciz_shell_ciz_host.dart` 模式）；`fttezMeshShell` 仍可供 splash 等非 shell 路由复用。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- checklist：[[2_领域/App-Store-审核风控/a面研发checklist/09-Flutter透明壳黑屏/SKILL]]
