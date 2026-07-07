# Mockoo audit-5 legal_urls 审计沉淀

> 日期：2026-07-06 · 包：`Mockoo-Flutter/Mockoo`

## 结论

1. **常量路径**：`sofrp_shell/sofrp_legal_url_lane.dart`（`SofrpLegalLane`）须文件名含 `legal*url*` 否则 `audit_legal_urls.py` 误报（Mockoo 由 `sofrp_legal_lane.dart` 重命名修复）。
2. **WebView 层**：`SofrpLegalWebWave` 已满足 wkwebview 3.17 override、`setOnHttpAuthRequest`、`addPostFrameCallback` 后 `loadRequest`。
3. **产品 MD**：`Mockoo - Steady & Revise.md` 须与 Dart 常量同步回填两条 URL，否则占位符会阻塞 ship prep；curl 200 可验可达性。
4. **无 `assets/legal/`**；设置页只读入口引用同一常量。

## 导航

- [[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]]
- [[2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
