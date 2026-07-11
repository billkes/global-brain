# cursor-ios-batch Pawioo shell bridge 20260707

- h5_shell Flutter 壳应保持单宿主页：WebView + on-load 注入信号 + 英文 Retry，不新增业务 Flutter 页面。
- `postMessage + CustomEvent` 可用 `JavaScriptChannel` 入站、`window.dispatchEvent(new CustomEvent(...))` 出站，信封统一 URL query 扁平串。
- `shelf+shelf_static` 本地媒体回显时以 Documents 根目录起 server，H5 侧读取 `http://127.0.0.1:{port}/{relativePath}`，避免 `file://` 与 base64。


## 导航
- 上级：[[4_归档/会话沉淀-已完成/索引-Pawioo]]
- 归档：[[4_归档/MOC-归档]]