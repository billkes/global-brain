# H5 导出卡 SVG blob 光栅化丢 frame 层（2026-07-07）

## 现象
H5 壳预览用 DOM 内联 SVG + 相对路径 `<image href="paaow_panels/...frame.png">` 正常；导出时把 SVG 序列化成 `Blob` URL 再画到 canvas，相对 href 无 base URL，hex frame PNG 层丢失，预览与 PNG 像素差 >2%。

## 修复模式
1. 预览与导出共用 `Paaow.ui.renderExportCard(data)`，固定 `viewBox="0 0 1080 1350"`，预览靠 CSS `aspect-ratio:4/5` 缩放，禁止预览/导出两套尺寸参数。
2. 启动时 `preloadExportFrame()` 将 frame PNG 转为 data URI 缓存；`renderExportCard` 与 `#export-card-root` 光栅化 clone 均使用该 URI。
3. `exportToPhotos` 只从 `#export-card-root` 取 SVG clone，不重建第二套模板。
4. export frame PNG 仍落盘于 vault `paaow_panels/`（WYSIWYG layer 2 资产规格）。

## 导航
- 上级：[[00_meta/MOC-全局大脑]]
- 相关：[[01_tech_common/cursor-ios-batch-pawioo-export-wysiwyg-audit-20260707]]
