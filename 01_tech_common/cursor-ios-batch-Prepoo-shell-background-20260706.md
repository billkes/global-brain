# Prepoo audit-9 shell_background

## 结论

- **PASS**：无透明壳黑屏泄漏。
- 主壳 `/home`：`ErbpvShellerpHostbv` 外包 `ErbpvShellerpBackdropbv` → Stack 首层 `ColoredBox(colorScheme.surface)` + grain @ 8–12%，内层 `Scaffold(backgroundColor: Colors.transparent)` + `NavigationBar`。
- Tab 切换用 `Obx` 条件 body（非 `IndexedStack`），三 Tab 子页无独立 Scaffold、无 `Colors.transparent`。
- push 子页（Checklist/Journal Detail、Store、Settings 等）走 theme `scaffoldBackgroundColor: surface`，无需再包 backdrop。
- `audit_shell_background.py` 仅认 `IndexedStack`+BottomNav → 本包报 N/A（exit 0）；Agent 仍须验 `ErbpvShellerpBackdropbv` 等价 GlobalBackground。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- checklist：[[2_领域/App-Store-审核风控/a面研发checklist/09-Flutter透明壳黑屏/SKILL]]
