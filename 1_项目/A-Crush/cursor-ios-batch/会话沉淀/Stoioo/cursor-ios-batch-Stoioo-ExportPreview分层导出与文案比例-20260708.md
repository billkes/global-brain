# Stoioo：Export Preview 分层导出 · SVG 文案比例 · 导出 QA（20260708）

> 活跃包 · `output/Stoioo-H5/Stoioo/` · S16 Export Preview · `h5_shell` · 前缀 `rvszp`

## 背景

Export Preview 美化后，用户反馈预览内文案与卡片比例失调；`Free actions: 0` 时 Save 易被误认为导出失败。对照 Pawioo 首包 h5_shell 导出踩坑，落地分层 canvas 终态；临时测试按钮验证通过后移除。

## 1. 预览文案比例

| 项 | 处理 |
|----|------|
| 画布 1080×1350 | 视觉锁不变 |
| SVG 字号偏小 | `buildSummarySvg` 放大约 1.35×（title 60、scene 28/20、行高 66） |

## 2. Pawioo 终态分层导出

### Flutter（`rv_bridge_rv_glyph_zp.dart`）

- boot：`rootBundle` → `Documents/cached/export_frame.png`
- media shelf：`Access-Control-Allow-Origin: *`
- 相册：`Gal.requestAccess()` → `photosAddOnly` fallback

### H5（`rvszp_entry.htm`）

- `fetchExportFrameBitmap` → 画 frame → `buildSummarySvg({skipBackdrop:true})` 内容层
- `rasterizeExportTimeline` → JPEG 0.88 · 15s 超时 · `showBarrier`
- `writeFile` → `saveImageToAlbum(path)`

### QA

- 曾加 `Test export (skip gate)`，验证通过后已移除

## 3. 计费门槛

| 状态 | 行为 |
|------|------|
| free > 0 | 扣免费次数后导出 |
| free = 0 且 coin ≥ 35 | 确认后导出 |
| coin < 35 | `Not enough coins` snack |

## 验收

- [x] 测试导出相册 WYSIWYG
- [ ] 冷启动验证 CORS + cached frame

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-export-frame-canvas-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export导出相册与frame背景-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
