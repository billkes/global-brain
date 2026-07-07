# Prepoo audit-5 legal_urls 审计沉淀

> 日期：2026-07-06 · 包：`Prepoo-Flutter/Prepoo`

## 结论

1. **批次 stub 可过**：`scripts/a_side/audit_legal_urls.py` 接受 `example.com` 双 URL + 产品 MD 占位；硬失败仅 `assets/legal/`、`loadHtmlString`。
2. **产品 MD 宜同步 Dart**：即使批次未回填真链，也应把 `Prepoo - Calm & List.md` 两条占位改为与 `erbpv_legal_erp_urls_bv.dart` 相同的 stub HTTPS，避免 stricter 脚本与 ship prep 文档漂移。
3. **欢迎页**：Checkbox 右侧须 `RichText` + `TapGestureRecognizer` 跳转 `/legal/privacy`、`/legal/terms`；禁止仅纯文本「Privacy Policy」不可点。
4. **WebView 层**：`ErbpvLegalWeberpViewbv` 须 `WebViewController.fromPlatformCreationParams` + `JavaScriptMode.unrestricted` + `onHttpAuthRequest` + `await setOnHttpAuthRequest` + `addPostFrameCallback` 后再 `loadRequest`；`pubspec` 已 `dependency_overrides: webview_flutter_wkwebview: 3.17.0`。

## 导航

- [[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]]
- [[2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Prepoo]]
