# Prepoo audit-extra-1 — Export WYSIWYG 学期支出摘要卡

**日期：** 2026-07-06  
**包：** Prepoo（`output/Prepoo-Flutter`）

## 审计结论

| 项 | 状态 |
|----|------|
| 预览/导出同一 `_erbpvBuildTermSummaryCardbv` → `ErbpvTermSummaryerpCardbv` | ✅ |
| `RepaintBoundary` 仅包 card（340pt 外层 `FittedBox`/`AspectRatio` 在 boundary 外） | ✅ |
| frame `tab_scene_alpha_ug.png` Stack 叠层可见 | ✅ |
| 340pt 预览 + 1080×1350 设计尺寸 + `toImage(pixelRatio:3)` | ✅ |
| Save 前 `precacheImage` + `endOfFrame` | ✅（已补） |

## 修复

1. **`erbpvCaptureAndSaveExportbv`** 缺 frame precache / layout flush → Save 前补 `precacheImage` + `WidgetsBinding.instance.endOfFrame`（对齐 Temioo）。
2. 预览页抽出 **`_erbpvBuildTermSummaryCardbv`** 单 builder，与视觉蓝图 WYSIWYG 命名对齐。
3. meta/tag 文案改 **`ErbpvToneerpVaultbv` onSurface** 显式字色，避免深色 App 下 `textTheme` 与 surface 对比漂移。

**文件：** `erbpv_journal_erp_views_bv.dart`、`erbpv_route_erp_map_bv.dart`、`erbpv_export_erp_card_bv.dart`

## 导航

- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Prepoo]]
