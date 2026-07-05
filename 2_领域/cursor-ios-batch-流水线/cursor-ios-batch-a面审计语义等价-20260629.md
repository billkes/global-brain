# cursor-ios-batch · Phase 6 a面审计语义等价修复（2026-06-29）

## 问题

87-0630 批次 Passoo / Steepo / Pureio Phase 5 自审通过，Phase 6 硬 regex 误杀：

| App | 脚本 | 根因 |
|-----|------|------|
| Passoo | audit_shell_background | 壳层用 `*ShellBackground` wrapper，surface ColoredBox 在 helper 文件 |
| Steepo | audit_audio_playback | 停录用 `await file.length()`，regex 只认 `lengthSync()` |
| Pureio | audit_dialog_textfield | helper 改名为 `pwkuPopwkuDialog`，且 unfocus 委托给 `*Dismiss*Keyboard` |

## 修复（cursor-ios-batch/scripts/a_side/）

- **shell_background**：认 wrapper 调用 + 类定义内 `ColoredBox(...surface)`
- **audio_playback**：认 `await *.length()` / `.length() <`
- **dialog_textfield**：按函数体语义发现 `*Pop*Dialog` / `*Defer*Controller*`，支持一层 delegate unfocus

## 原则

Phase 6 保留客观硬检（analyze、依赖、禁词）；语义等价项与 Phase 5 对齐，**不认死字面 token**。

已同步至 global-brain `2_领域/App-Store-审核风控/a面研发checklist/06|08|09` 下同名脚本。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
