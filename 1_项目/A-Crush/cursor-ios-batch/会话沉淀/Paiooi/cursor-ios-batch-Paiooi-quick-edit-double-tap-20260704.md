# Paiooi audit-extra-1 double-tap quick edit

| 项 | 说明 |
|----|------|
| **检查** | `审计计划.md` audit-extra-1 — Band Detail **or** Reading Detail double-tap quick edit |
| **缺口** | Band Detail 已实现；Reading Detail 仅展示 PPM 大数字，**无** `onDoubleTap` → 不满足 `功能文档.md`「ppmValue double-tap opens Quick Edit」与 `lastEditedAt` 持久化 |
| **修复** | 新增 `piaii_mesh_gate/piaii_quick_edit_mesh_gate.dart`：400ms debounce · gesture unlock SnackBar · haptic · 调 `PiaiiModaliiSheets.piaiiShowiiQuickEditSheet` |
| **Reading Detail** | Apply → `PiaiiUpdateiiReadingFieldAction(piaiiPpmii:)` → reducer 设 `piaiiEditediiAt` → middleware `piaiiSaveiiReadings` |
| **Band Detail** | Apply → `PiaiiSetiiDetailSamplePpmAction`（内存 sample，无 lastEditedAt） |
| **Sheet 校验** | `_PiaiiQuickEditiiSheet`：`PiaiiAppFeatureFlags.piaiiPpmiiMin/Max` 0.0–5.0；无效 inline **Enter a value between 0 and 5**；有效 `piaiiPopiiDialog` 关 sheet |
| **勿漏** | 批次 Programmer 常只接 Band Detail；Reading Detail 须单独接 double-tap + Redux 更新路径 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
