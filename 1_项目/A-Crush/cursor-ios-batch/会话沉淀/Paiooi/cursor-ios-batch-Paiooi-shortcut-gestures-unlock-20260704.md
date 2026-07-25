# Paiooi audit-extra-6 shortcut gestures unlock

| 项 | 说明 |
|----|------|
| **检查** | `审计计划.md` audit-extra-6 — unlock screen + locked double-tap gate |
| **解锁屏** | `PiaiiShortcutsUnlockiiLayer`：未解锁 tile `Stack` + `Icons.lock_outline`；coin 确认后 `PiaiiUnlockiiGestureAction` |
| **持久化** | middleware `piaiiSaveiiUnlockedGestures` → prefs key `shortcut_gestures_unlocked_v1`（JSON array）；hydrate 在 `PiaiiHydrateiiAction` |
| **Bundle** | reducer：`full_gesture_pack` 时追加 `quick_ppm_bump/note_append/zone_switch/export_trigger`；`piaiiIsiiGestureUnlocked` 亦认 `full_gesture_pack` token |
| **双击门** | `piaii_mesh_gate/piaii_quick_edit_mesh_gate.dart`：未解锁 `quick_ppm_bump` → SnackBar **Unlock custom shortcuts on CalmDesk**；解锁后开 Quick Edit sheet（Band + Reading Detail 已接） |
| **审计边界** | 通过标准看 `审计计划.md` pass criteria（SnackBar + unlock 后 sheet）；`功能文档.md`「双击槽 lock overlay」为产品文案，非本项硬门槛 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
