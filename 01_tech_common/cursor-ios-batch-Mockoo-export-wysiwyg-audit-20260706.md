# Mockoo audit-extra-1 — Export WYSIWYG 导出预览

**日期：** 2026-07-06  
**包：** Mockoo（`output/Mockoo-Flutter`）

## 审计结论

| 项 | 状态 |
|----|------|
| 预览/导出同一 `_sofrpExportBuilderMo` | ✅ |
| `RepaintBoundary` 仅包 card | ✅ |
| frame `export_kqa_timeline_frame_dy.png` 可见 | ✅ |
| 水印层随 `active_watermark_style_v1` 四档差异化 | ✅（已修） |
| 340pt 预览 + 1080×1350 capture | ✅（已修 `pixelRatio=1080/340`） |

## 修复

1. **`pixelRatio: 3.0`** 产出 1020×1275 ≠ 1080×1350 → 常量 `_sofrpCaptureRatioMo = 1080/340`。
2. 水印仅改文案、stamp 视觉固定 → `_sofrpWatermarkLayerMo` 按 styleId 调 angle/opacity/serif 字。
3. 缺 `precacheImage` + `endOfFrame` → Save 前双图 precache。
4. 旋转 stamp 可能被裁 → `Stack(clipBehavior: Clip.none)`；导出区固定 `#FFF6F0` / `#3D3229` 字色。

**文件：** `sofrp_export_preview_wave.dart`

## 导航

- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
