---
name: check-h5-deflavor
description: >-
  带壳 H5 产包后加工 **编组 E**：H5 L0 去网页味 + **全站滚动区禁可见滚动条** + Native WKWebView 去风味 +
  交互 pitfalls（stopPropagation / 双击 / accessory）。碰到违规即修。
---

# 编组 E · H5 去风味

> 《H5去风味规范.md》§4 · 流水线 `collect_h5_deflavor_violations` · brain `h5-deflavor-interaction-pitfalls-20260707`

> **滚动条范围**：**凡出现滚动的区域**（列表、表单、Modal/Sheet、Legal、Store、Settings、Hub 等）均须去网页味 — **禁止可见系统滚动条**；不只 Legal 一页。

## 检测

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_deflavor_audit import collect_h5_deflavor_violations
for i in collect_h5_deflavor_violations(Path('<工作区>')):
    print(i)
"

# 须先 build:deploy，baseline 审计读 h5_site 内联 CSS
cd <工作区>/h5 && npm run build:deploy

# 补充人工 rg（自动化未覆盖时）
rg 'stopPropagation|touchstart.*blockFast|eruda' <工作区>/h5/src
rg 'scrollbar-thumb|::-webkit-scrollbar[^{]*\{[^}]*display\s*:\s*block' <工作区>/h5/src --glob '*.{vue,css,scss}'
rg 'overflow-y:\s*(auto|scroll)|overflow:\s*auto' <工作区>/h5/src --glob '*.{vue,css}'   # 有滚动处须核对无可见滚动条
rg 'WebViewDeflavor|inputAccessoryView|StripDoubleTap' <工作区> --glob '*.{m,swift}'
rg 'overflow-x:\s*hidden' <工作区>/h5/src/styles/global.css
rg 'showsVerticalScrollIndicator\s*=\s*false|showsHorizontalScrollIndicator\s*=\s*false' <工作区> --glob '*.{m,swift}'
```

判定：

| 层 | 要求 |
|----|------|
| H5 L0 | tap-highlight 透明 · **全局** `::-webkit-scrollbar { display: none }` · user-select（input 除外）· safe-area · viewport-fit=cover |
| H5 源码 | `html/body { overflow-x: hidden }` · `-webkit-text-size-adjust: 100%` |
| **全站滚动区** | 任意 `overflow-y: auto/scroll` 容器（Legal / 列表 / Modal / Store 等）**禁** `scrollbar-thumb`、**禁** `::-webkit-scrollbar { display: block }`；可滚动但**不可见**系统滚动条 |
| Legal（子集） | `verify_h5_legal_ui` PASS — 长文滚动仅 mask 渐变，不单独开网页滚动条样式 |
| Native | `WebViewDeflavor` + `install()` · `scrollView.showsVerticalScrollIndicator = false` · strip 双击缩放 · **禁** `isTextInteractionEnabled=false` |
| 交互 | 无 panel `stopPropagation` · 无 `touchstart` 双敲守卫 · 无 eruda |

**滚动条自检（逐屏）**：Settings / Hub 列表 / Legal / Store ticket rail / 表单 Sheet — 冷启动后纵向滑动，**不得**露出 iOS 网页式滚动条或 `scrollbar-thumb` 色块。

深读：[[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] · [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]

## 修复

1. **L0 回归**：补 `h5/src/styles/global.css` 基线段（或 `sync_h5_layout_contract` / legal kit 同步块），确保 **全局** `::-webkit-scrollbar { display: none; width: 0; height: 0; }`，再 `npm run build:deploy`。
2. **全站滚动条**：扫 `h5/src/views/**`、`components/**`、scoped CSS — 删所有 `scrollbar-thumb` / `::-webkit-scrollbar { display: block }` / 可见 track 样式；**Legal 只是其中之一**，列表 Modal 等同理。
3. **Legal 长文**（若有）：保留 `mask-image` 底部渐变暗示可滚；勿为 Legal 单独「开」网页滚动条。
4. **Native**：确认 `{Prefix}WebViewDeflavor` 在 `AppDelegate` `install`；`HostController` 调 `patchWebView` + strip double-tap；`WKScrollView` 关 `showsVerticalScrollIndicator` / `showsHorizontalScrollIndicator`。
5. **交互**：删 veil/panel `stopPropagation`；`blockFastDoubleTap` 仅 `touchend`。
6. **OC/Swift 改动后** `xcodebuild` 模拟器复编；复测上述各滚动屏。

## 提交信息

```
fix(h5): 补齐去风味 L0 与 WKWebView 交互

tap-highlight/全局 scrollbar/safe-area/overflow-x；全站滚动区禁可见滚动条；Native accessory 与双击缩放。
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 规范：[[h5-shell-pipeline/docs/H5去风味规范]]（业务仓路径）
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
