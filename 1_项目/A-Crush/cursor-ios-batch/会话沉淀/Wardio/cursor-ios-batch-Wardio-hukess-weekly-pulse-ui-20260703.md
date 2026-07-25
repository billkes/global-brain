# Wardio — Week Wardrobe Pulse 页面与导出预览 UI 精修

**Date:** 2026-07-03 · **Package:** Wardio (cursor-ios-batch) · **Session:** hukess-end

## 任务

设计与美化 **Week Wardrobe Pulse** 主页面及 **Weekly Pulse Export Preview** 预览/导出卡效果。

## 视觉锁依据

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-designer-visual-lock-20260703.md`
- oat+taupe、flow panel 18pt、DM Serif KPI + Source Sans 3、statistics-forward 空态（icon only，KPI 用 `0`/`—`）
- sparkline 配 `sparkline_wrd_kpi_band.png` 底纹；导出卡用 `export_wrd_weekly_pulse_frame.png`（3:4 WYSIWYG）

## 改动文件

| 文件 | 变更 |
|------|------|
| `wrdui_weeklyui_pulse_layer.dart` | 2×2 KPI 网格、week 头部（analytics icon）、staggered dividers、daily sparkline+Mon–Sun、可点「Export card preview」、AppBar Export 图标按钮 |
| `wrdui_exportui_card_widget.dart` | `WrduiWeeklyuiCardWidget`：header band、2×2 指标、sparkline+taupe 底栏；空态 Harmony/Season 显示 `—` |
| `wrdui_weeklyui_export_preview.dart` | 卡片阴影预览框、金币 flow panel、`initState` → `wrduiClearSnackui()`、保存用 `wrduiShowSnackui` |

## 踩坑/约定

1. **空态数值**：`wrduiLooksuiCount == 0` 时 Harmony、Dominant season 用 `—`，避免 `— 0%`。
2. **SnackBar 遮 CTA**：预览页入口 `initState` 清 root messenger snackbars（同 Capsule Export Preview 模式，见 `cursor-ios-batch-Wardio-programmer-snackbar-export-20260703.md`）。
3. **复用模式**：主页面 sparkline 与 BlendDesk 一致——KPI band @ ~22% opacity + `WrduiSparklineuiChart`。
4. **未改**：store 统计逻辑、测试用例、frame 栅格资产路径。

## 验证

- `flutter analyze` 三文件无 issue。

## 入口

Drawer → Metrics → **Week Pulse**；或 PulseGrid → Week Pulse tile；BlendDesk 快捷工具栏 weekPulse。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
