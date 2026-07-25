# Wardio — SnackBar 遮擋 Export CTA（widget test + UX）

| 项 | 结论 |
|----|------|
| **现象** | `main_tool_flow_test` tap **Save to Photos** → hit test 命中 SnackBar；`Capsule card saved to Photos` Found 0 |
| **根因** | Compose **Save Look** 後 root `ScaffoldMessenger`（`wrduiRootMessengeruiKey`）仍顯示 **Look saved**；push **Capsule Export Preview** 後 SnackBar 疊在底部 **Save to Photos** 上 |
| **修复** | `wrduiClearSnackui()` + 在 `WrduiCapsuleuiExportPreview.initState()` 清 snackbars |
| **通用** | 跨页 push 若底部有 primary CTA，上一页 SnackBar 可能遮 tap；入口页 initState 或 push 前 `clearSnackBars()` |
| **案例** | Wardio Phase 7 Programmer fix（2026-07-03） |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
