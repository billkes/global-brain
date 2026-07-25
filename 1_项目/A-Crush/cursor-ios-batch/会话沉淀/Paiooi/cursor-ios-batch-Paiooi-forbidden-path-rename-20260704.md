# Paiooi iron-3：禁止语义路径片段

> 2026-07-04 · Auditor iron-3

## 结论

Programmer 阶段常见漏网：`piaii_shared_widgets.dart`（`_widgets`）、`piaii_token_service.dart`（`_service`）。审计 grep 应扫 **路径/文件名**，不只 import 行。

## 修复模式

| 原文件名 | 替换 | 原因 |
|---------|------|------|
| `piaii_shared_widgets.dart` | `piaii_shared_glyphs.dart` | `_widgets` 在 `FORBIDDEN_NAME_FRAGMENTS` |
| `piaii_token_service.dart` | `piaii_token_mesh_gate.dart` | `_service` 禁止；类名 `PiaiiTokeniiService` 可保留（CSV `iapModuleName`） |

批量更新同目录下 14 个 spark_zone import；mesh_gate 仅 coin_store 引用 token 文件。

## 预防

Phase Programmer 收尾加一步：`find lib -name '*_widgets*' -o -name '*_service*'` 与 `主题代码布局.txt` 的 `FORBIDDEN_NAME_FRAGMENTS` 对齐。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
