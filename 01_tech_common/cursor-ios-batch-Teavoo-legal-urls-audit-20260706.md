# Teavoo audit-5 legal_urls 审计沉淀

> 日期：2026-07-06 · 包：`Teavoo-Flutter/Teavoo`

## 结论

1. **Dart 已填真链**：`fttez_skin/fttez_legal_urls.dart` 两条 docs.qq（与 Braoio 批次同链）；`audit_legal_urls.py` batch 版 exit=0。
2. **产品 MD 须同步**：`Teavoo - Serene & Steep.md` 仍留 `[Link Placeholder]` 会阻塞 stricter ship prep；Auditor 已回填与 Dart 相同 URL。
3. **WebView 层待后续项**：`FttezLegalWebView` 缺 `setOnHttpAuthRequest` + `addPostFrameCallback` 延后 load（见 `Flutter-legal-webview-pitfalls.md`）— 属真机冒烟/非 audit-5 硬门槛，但上架前须补。
4. **无 `assets/legal/`**；欢迎页 Checkbox 富文本 + 设置只读入口均走 `/legal` 常量。

## 导航

- [[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]]
- [[2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
