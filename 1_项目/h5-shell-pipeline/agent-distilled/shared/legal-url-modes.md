# Legal：弹层 vs 外开（二选一）

## Must

- Welcome / Settings（及 Inventory 声明处）共用一个 `openLegal(kind)` 入口。
- **模式 A（流水线默认）**：`privacyUrl` / `termsUrl` 为空或非有效 `https://` → MD bundled + 包内 Legal Overlay 读全文。
- **模式 B**：对应 kind 配了**真实可访问** HTTPS → Bridge **`openExternalUrl`**（或等价原生 open）；**禁止**主 WKWebView `load` 第三方域。
- 同一入口按 URL 分支；勿对同一 kind 又弹层全文又自动外开混用。

## Never

- 假链 / 占位 `https://example.com` / 不可访问 Docs 冒充模式 B。
- 主 WebView 直接跳 Google Docs 等外域。
- 把加工阶段才填的在线链写进产包默认台账却不实现外开分支。

## Check

- 空 URL：点协议 → Overlay 有全文，无外跳。
- 有效 HTTPS：点协议 → 系统浏览器打开，主 WebView URL 不变。
