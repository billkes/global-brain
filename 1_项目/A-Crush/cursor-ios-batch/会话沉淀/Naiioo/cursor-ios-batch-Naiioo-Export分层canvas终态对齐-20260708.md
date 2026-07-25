# Naiioo：Export 分层 canvas 终态对齐 Pawioo（20260708）

> `output/Naiioo-H5/Naiioo/` · Stats Export Preview · commit `5b63fed`

## 背景

审计发现 Naiioo 仍用整段 SVG 内嵌 frame dataURI 栅格化，存在 WKWebView 静默挂死风险（与 Stoioo 修前同型）。

## 修复

### Dart `zsnar_nova_unit_anchor.dart`

- `_cachezsExportFrame` → `cached/export_frame.png`
- `_servezsMediaRequest` 加 CORS
- `_savezsImageAlbum` 先 `Gal.requestAccess()`

### H5 `zsnar_core.js`

- `rasterizeExportTimeline` 分层 canvas
- `buildSummarySvg(data, { skipBackdrop: true })`
- `handleExportSave`：15s 超时 · JPEG 0.88 · `writeFile` → `saveImageToAlbum`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-export-frame-canvas-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ExportPreview分层导出与文案比例-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
