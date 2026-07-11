# Pawioo 导出预览同构审计结论（2026-07-07）

- 预览与导出必须复用同一个卡片构建器（本次用同一 `SVG builder` 产出 preview 与 export），否则容易出现 frame/watermark 与字段布局不一致。
- WebView 桥接导出若要落地 PNG，`writeFile` 需支持 `base64 -> bytes` 写入；仅字符串写入会导致相册保存失败或假成功。

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
