# Bakioo 周末计划导出预览美化（2026-07-03）

**项目**：`cursor-ios-batch/output/Bakioo-Flutter/Bakioo`  
**文件**：`kaibu_weekend_kab_export.dart`

## 现象

导出预览卡仅标题 + 纯文字配方 + 难度 badge；Sun 列空白；无缩略图；大面积留白。

## 修复

| 区域 | 改动 |
|------|------|
| 卡头 | 副标题「N bakes scheduled」+ primary 4px 强调线 |
| 列头 | SAT/SUN 胶囊 pill |
| 列间 | 竖向分隔线 |
| 配方槽 | 斜切条 + 封面缩略图 + FittedBox 标题 + 难度/类型双 badge |
| 空列 | 「Open day」占位 + weekend 图标 |
| 预览页 | 顶部说明文案；双层阴影；剩余次数 warning pill |
| 导出 | `precacheImage` 扩展至配方 `FileImage` |

## 铁则（复用）

- WYSIWYG：预览/导出同一 `KaibuWeekendPlanExportCardiu`（1080×1440）
- 槽位：`LayoutBuilder` 定 thumbH + `FittedBox(scaleDown)` 全文案
- 缩略图：复用 `kabResolveMediaFile` + `KaibuRecipeKabThumbiu` 同路径

## 验收

`main_tool_flow_test.dart` pass

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
