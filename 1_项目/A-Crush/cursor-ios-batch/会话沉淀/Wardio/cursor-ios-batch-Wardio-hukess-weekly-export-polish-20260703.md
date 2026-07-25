# Wardio — Weekly Pulse Export Preview 导出卡美化（hukess-commit）

**Date:** 2026-07-03 · **Package:** Wardio (cursor-ios-batch)

## 现象

- 导出卡 KPI 与 `export_wrd_weekly_pulse_frame.png` 头带槽位错位，内容溢出 cream 区白边
- 重复 header 色带 + 自绘 taupe 底栏与 frame 内置 footer 叠层
- sparkline 被中央色带裁切；预览页单层阴影、金币说明弱

## 修复

| 文件 | 变更 |
|------|------|
| `wrdui_exportui_card_widget.dart` | `LayoutBuilder` 按 24%/13% 划分头带/底栏；左标题 + 右 2×2 compact KPI；cream 区 sparkline + Mon–Sun；移除重复底栏 |
| `wrdui_weeklyui_export_preview.dart` | 双层阴影（boundary 外）、WYSIWYG 说明文案、金币 flow panel 双行说明、`precacheImage` frame |

## 铁则

- **WYSIWYG**：阴影在 `RepaintBoundary` 外；导出与预览同一 `WrduiWeeklyuiCardWidget` 树
- **Frame 对齐**：头带 KPI 用 compact 字号（20/13 pt）嵌入 frame 右侧四槽，勿全宽叠色带

## Commits（hukess-commit · 2）

1. `feat(导出): 重构 Weekly 导出卡布局对齐 frame 槽位`
2. `feat(界面): 精修 Weekly Pulse Export Preview 预览页壳`

## 验证

- `flutter analyze` 两文件 0 issue

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
