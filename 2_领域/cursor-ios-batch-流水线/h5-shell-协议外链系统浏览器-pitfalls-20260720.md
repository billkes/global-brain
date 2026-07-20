# h5_shell · 协议外链系统浏览器 pitfalls

> 2026-07-20 · 案例：Letioo / Meowio / Yeario / Reviio

## 现象

产品要求 Privacy / Terms 打开 **Google Docs（或其它 HTTPS）**，走系统浏览器，而非 H5 `LegalOverlay` 内置 MD。

## 默认 vs 覆盖

| 模式 | 行为 | 规范来源 |
|------|------|----------|
| **默认（编组 D）** | MD → `*_legal_bundled` + `LegalOverlay` 弹窗 | `H5-Bridge协议` · 编组 D checklist |
| **产品覆盖** | Bridge 外开 URL；禁主 WebView 裸跳 | 产品交付要求 |

两种模式**勿混用同一入口**：要么弹层看全文，要么外开在线文档。

## 实现要点（Swift 壳）

1. Bridge action：`openExternalUrl { url }` **或** 复用 `openLegal { doc, url }` 后原生 `UIApplication.shared.open`
2. **禁止**主 WKWebView `load(url)` 到第三方域
3. H5 失败兜底：`window.open(url, '_blank')`（浏览器预览可用；真机依赖 Bridge）

## 包间差异

| 包 | 形态 |
|----|------|
| Letioo / Meowio | 保留 LegalOverlay 说明 +「Open online document」再外开 |
| Yeario | **跳过弹层**，Welcome/Settings 点链直接 `openExternalUrl` |
| Reviio | **跳过弹层**，入口统一 `store.openLegal`（Welcome/Me 共用）→ `openExternalUrl`；`LegalOverlay` 保留不触发 |

## 检测

```bash
rg "openExternalUrl|openLegalLink|LEGAL_URLS|docs.google.com" <工作区>/h5/src
rg "openExternalUrl|UIApplication.shared.open" <工作区>/ios --glob '*.swift'
```

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 案例：[[1_项目/h5-shell-pipeline/_sessions/Reviio/h5-shell-pipeline-Reviio-协议外链系统浏览器-20260720]] · [[1_项目/h5-shell-pipeline/_sessions/Yeario/h5-shell-pipeline-Yeario-协议外链系统浏览器-20260720]] · [[1_项目/h5-shell-pipeline/_sessions/Letioo/h5-shell-pipeline-Letioo-协议在线链接-20260716]]
