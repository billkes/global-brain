# Skinoo hukess — Season goal progress 弹窗美化（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 触发

Glowplan 点进度环 → 「Season goal progress」弹窗截图 → 美化

---

## 交付

| 项 | 文件 |
|----|------|
| scale-in bottom sheet 壳 | `ikbsy_dialog_iks_gate_me.dart` |
| Donut + 三列 stat + Close | 同上 `_IkbsyGoalBreakdownSheetby` |
| Donut Semantics 标签（测试/无障碍） | `ikbsy_shared_iks_widgets_me.dart` |

---

## 对齐

Create Folder / Check-in 弹窗：`showGeneralDialog` + `SizedBox(width)` + handle + icon 头 + FilledButton

---

## 测试 Key

- `iks_goal_breakdown_close_me`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
