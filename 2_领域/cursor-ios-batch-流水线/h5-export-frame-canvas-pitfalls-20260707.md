# h5_shell Export frame · Canvas 导出踩坑

> 跨项目 · h5_shell 整卡导出至系统相册

## 现象

- 预览 SVG `<image href="相对路径/frame.png">` 正常，导出 PNG **缺蜂巢/边框层**
- 或导出 **直接失败**（`toDataURL` SecurityError / Bridge 无回调）
- 双 Toast、相册权限不弹

## 根因链

1. **预览 vs 导出不同源**：SVG 内相对 href 在 DOM 可渲染；Canvas blob/SVG 光栅化无 base URL → frame 丢失
2. **Canvas 污染**：`Image.src = 相对路径或跨域 localhost` 直接画 canvas → `toDataURL` 抛错 → 整链失败
3. **Bridge 体积**：1080×1620 JPEG base64 经 query 一次 postMessage → 静默失败
4. **localhost 无 CORS**：WebView 页与 `127.0.0.1:mediaPort` 跨源 fetch 被拒
5. **Snack 重复**：Bridge `onEvent` 与 H5 回调各弹一次

## 修复模式（Pawioo 20260707 验证）

```
Flutter boot
  └─ rootBundle → Documents/cached/export_frame.png
  └─ shelf 静态服务 + Access-Control-Allow-Origin: *

H5 exportToPhotos
  └─ getDeviceInfo → mediaPort
  └─ fetch(http://127.0.0.1:port/cached/export_frame.png) → blob → drawImage（不污染）
  └─ paintExportCardCanvas(content, skipBackdrop)
  └─ writeFile 分片(base64url) → saveImageToAlbum(path only)
  └─ Gal.requestAccess + permission_handler fallback
```

## 禁止

- 预览/导出两套布局参数（须共用 `exportCardData` + 同 scale）
- 单次 Bridge 传整段 export base64
- 用 tainted frame Image 画导出 canvas
- 仅热重载 H5 而跳过原生 CORS / cache copy

## 参考实现

- 工作区：`output/Pawioo-Flutter/Pawioo/`
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export导出相册与frame背景-20260707]]
- **Stoioo 20260708**：`output/Stoioo-H5/Stoioo/` — [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ExportPreview分层导出与文案比例-20260708]]
- **Naiioo 20260708**：`output/Naiioo-H5/Naiioo/` — [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Export分层canvas终态对齐-20260708]]

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[h5-wkwebview-双击放大镜-pitfalls-20260707]] — 同包 Export 早期分层栅格化
- [[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-h5-svg-export-frame-datauri-20260707]]
