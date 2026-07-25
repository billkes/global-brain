# Pawioo · Export 导出相册 + frame 背景 WYSIWYG

> 2026-07-07

## 背景

用户反馈 Export Preview 页 **Publish to Photos** 需改为导出文案；点击后仅弹提示无效果 / 双 Toast / 无相册权限弹窗；后续保存成功但 **蜂巢 frame 背景丢失**；再改后直接失败。

工作区：`output/Pawioo-Flutter/Pawioo/` · vault `assets/paaow_vault/` · Bridge `paaow_dock_ao_mesh.dart`

## 1. 文案

- 按钮：`Publish to Photos` → **`Export to Photos`**
- 文件：`paaow_render.js` `renderExportPreview()`

## 2. 导出失败（多轮根因）

| 轮次 | 现象 | 根因 | 处理 |
|------|------|------|------|
| A | 仅「Preparing…」后无动作 | SVG/blob 光栅化失败；Bridge 大图 base64 无回调 | Canvas 2D 绘制；writeFile 分片；15s 超时 |
| B | 双 Toast、无权限 | Bridge `onEvent` 与 H5 回调重复 snack；未到 `saveImageToAlbum` | 导出相关 Bridge 错误静默；`Gal.requestAccess` + `permission_handler` 双路径 |
| C | 保存成功无 frame | `_exportFrameUri` 预加载失败；预览 SVG 用相对路径仍可见 | 误判为预加载问题，改用 tainted Image → **toDataURL SecurityError 直接失败** |
| D | 仍无 frame | localhost fetch frame 无 CORS；2.3MB PNG → data URI 过大易失败 | 见 §3 终态方案 |

## 3. 终态方案（WYSIWYG frame）

### 3.1 Flutter 侧

**文件**：`lib/paaow_pawioo/paaow_mesh_dock/paaow_dock_ao_mesh.dart`

- `bootaoServices()`：`rootBundle` 复制 frame 至 Documents **`cached/export_frame.png`**
- 媒体 shelf 增加 **CORS**（`Access-Control-Allow-Origin: *`），供 WebView `fetch` 本地图
- `saveImageToAlbum`：`Gal.requestAccess()` → 失败再 `Permission.photosAddOnly` / `photos`
- `writeFile` / `writeFileBegin|Append|Finish`：base64url 分片写入 exports
- 常量：`vaultaoExportFrameAsset` · `vaultaoExportFrameCache`

### 3.2 H5 侧

**文件**：`assets/paaow_vault/paaow_panels/paaow_core.js`

- **`paintExportCardCanvas`**：与 `renderExportCard` 同坐标；`skipBackdrop` 支持分层
- **`rasterizeExport`**：`_ensureMediaPort` → `_fetchExportBitmap(localhost cached URL)` → 画 frame → 叠内容 → JPEG 0.85
- **`exportToPhotos`**：`writeFile`(分片) → `saveImageToAlbum`（仅 path，不传大图 base64）
- **`preloadExportFrame`**：可选缓存 `_exportFrameUri` 供 SVG 预览；预览 href 优先 `_exportFrameUri` → `mediaUrl(cached)` → 相对路径
- Bridge 导出错误带 `callbackId` 时 **不重复 snack**

### 3.3 铁律（h5_shell Export）

1. **禁止**把 WebView 相对路径 PNG 直接 `drawImage` 再 `toDataURL`（canvas tainted）
2. frame 必须经 **同源 blob**（fetch + CORS localhost）或 **data URI（由 blob 生成）** 绘制
3. 大图导出走 **Documents 写文件 + saveImageToAlbum(path)**，禁止单次 Bridge 塞整段 base64
4. 预加载失败时导出应 **降级无 frame 仍可保存**，不可因 frame 污染导致整链失败
5. 原生层变更（CORS / cache copy）须 **全量 Run**，仅热重载 H5 不够

## 4. 改动文件清单

| 文件 | 变更摘要 |
|------|----------|
| `paaow_render.js` | Export to Photos 文案 |
| `paaow_core.js` | Canvas 导出、frame 加载、writeFile 分片、Bridge snack 去重 |
| `paaow_dock_ao_mesh.dart` | frame 缓存、CORS、writeFile 分片、Gal/permission 相册 |

## 5. 验证

1. Stop → `flutter run` 全量重启
2. Export Preview 与相册 PNG：**蜂巢 frame + 文字层** 一致
3. 首次导出弹出相册权限；拒绝时提示 `Photo access is required to save exports.`
4. 仅一条失败 Toast（无 Bridge 重复）

## 6. 关联前置会话

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export预览与去风味双击-20260707]] — 1080×1620 · SVG 分层栅格化初版
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export预览放大-20260707]] — 预览全宽 2:3
- [[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-h5-svg-export-frame-datauri-20260707]] — frame dataURI 模式（已演进为 localhost+CORS）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-export-frame-canvas-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
