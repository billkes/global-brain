# Phase 6 协议链接产包策略（2026-07-02）

## 结论
产包阶段**允许**：
- `{App} - *.md` 保留 `[Link Placeholder]` / 空占位
- Dart `*legal*urls*.dart` 使用 `https://example.com/privacy-policy` 等 **stub HTTPS**

`audit_legal_urls.py` 仅硬拦：`assets/legal/`、`loadHtmlString`、pubspec 声明 bundled legal。

## 上架前
执行 `docs/commands/协议链接命令.md` 回填真实 URL。

## Nailoo 当前卡点（非协议）
Phase 6 仍可能被 `iap_loading`、`shell_background` 硬拦 — 与协议无关。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
