# Teavoo audit-extra-1 — Export WYSIWYG 年度旅行预算核查卡

**日期：** 2026-07-06  
**包：** Teavoo（`output/Teavoo-Flutter`）

## 审计结论

| 项 | 状态 |
|----|------|
| 预览/导出同一 `_fttezBuildYearReconciliationCard` → `FttezExportCard` | ✅ |
| `RepaintBoundary` 仅包 card（340pt `AspectRatio`+`FittedBox` 在 boundary 外） | ✅ |
| frame `export_reconcile_frame_xr.png` Stack 叠层可见（`clipBehavior: Clip.none`） | ✅ |
| 顶 140pt metal grain overlay @10% | ✅ |
| Save：`precacheImage`(frame+grain) → `endOfFrame` → `toImage(pixelRatio:3)` → `Gal` | ✅ |
| 固定 `fttezExportInk`/`fttezExportMuted` 防深色 App 导出不可读 | ✅ |

## 修复

1. 抽出 `_fttezBuildYearReconciliationCard` 单 builder；预览补 `SizedBox(width:340)` + `AspectRatio(1080/1350)`。
2. Save 前补 `precacheImage` + `endOfFrame`（对齐 Prepoo/Temioo）。
3. `FttezExportCard` 全卡 grain 改为 `Positioned` 顶 140pt header band；`DefaultTextStyle` 固定墨色。

**文件：** `fttez_voyage_flows.dart`、`fttez_export_card.dart`

## 导航

- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
