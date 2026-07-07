# Temioo audit-9 shell_background

## 结论

- `audit_shell_background.py` 只认 shell 文件**文本内**的 `ColoredBox(color: Theme.of(context).colorScheme.surface)` 或类名**精确以** `GlobalBackground`/`ShellBackground` 结尾的 wrapper（`\w*GlobalBackground` 不含后缀 `ciz`）。
- 等价 helper 名如 `tcizMeshcizShell` 或类名 `TcizGlobalBackgroundciz` **不会**通过脚本，即使实现里已有 surface 底色。
- 修复：主壳 `tciz_shell_ciz_host.dart` 内联 `Stack` 首层 `ColoredBox(colorScheme.surface)` + mesh + 透明 Scaffold；splash/welcome 可继续用 `TcizGlobalBackgroundciz` 委托。

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
-  checklist：[[2_领域/App-Store-审核风控/a面研发checklist/09-Flutter透明壳黑屏/SKILL]]
