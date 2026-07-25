# Quiloo h5_swift_shell — Build Agent 首包落地（20260709）

## 结论

`h5_swift_shell` 可按 **Part1 计划 → Part2 纯 Swift WKWebView 壳 → Part3 `h5_monolith` 远程站** 一次跑通；无 Flutter/`pubspec` 业务 UI。

## 壳侧要点

- Bridge 七维：`WKScriptMessageHandler` + `app-callback://` + `{action,data}` + `app-asset://` + HTTP-like 错误码；handler 在首 load 前注册。
- `native.check` 必含 token：`WKWebView` / `WKScriptMessageHandler` / `shellReady` / `readFile` / `writeFile` / `pickImage` / `saveImage` / `purchase` / `restorePurchases` / `mediaServe`；禁 `SFSafariViewController`。
- 公开符号避免 `h5`/`web`/`bridge`/`webview` 片段（用 `PyquyRootController` / `portalView` 等）。

## H5 monolith

- 单文件 `h5_site/pyquy_entry.htm` + `pyquy_panels/pyquy_legal_bundled.js`（`sync_h5_legal_bundled`）。
- Overlay：`render(base.path, base.params) + U.render(path, …)` 字面量过 `verify_h5_overlay_stack`。
- Welcome：`c-pyquy-welcome-title` / trust `<li>×≥2` / disabled Agree；Legal `formatLegalBody` + flex column card。

## Plan gate

- Overrides 颜色列勿写未登记 token（如 `transparent`）→ `[SEL-020]`。
- `packType: h5_swift_shell` 须写入登记信息，否则 h5 audit SKIP。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-stoioo-h5-monolith-implementer-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-hathoo-h5-resume-audit-fixes-20260709]]
