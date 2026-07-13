---
name: check-h5-deflavor
description: >-
  带壳 H5 产包后加工 **编组 E（#18）**：H5 L0 去网页味 + Legal 滚动 + Native WKWebView 去风味 +
  交互 pitfalls（stopPropagation / 双击 / accessory）。碰到违规即修。
---

# 18 H5 去风味 · 编组 E

> 《H5去风味规范.md》· 流水线 `collect_h5_deflavor_violations` · brain `h5-deflavor-interaction-pitfalls-20260707`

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
rg 'stopPropagation|touchstart.*blockFast|eruda|scrollbar-thumb' <工作区>/h5/src
rg 'WebViewDeflavor|inputAccessoryView|StripDoubleTap' <工作区> --glob '*.{m,swift}'
rg 'overflow-x:\s*hidden' <工作区>/h5/src/styles/global.css
```

判定：

| 层 | 要求 |
|----|------|
| H5 L0 | tap-highlight 透明 · 全局 scrollbar none · user-select（input 除外）· safe-area · viewport-fit=cover |
| H5 源码 | `html/body { overflow-x: hidden }` · `-webkit-text-size-adjust: 100%` |
| Legal | `verify_h5_legal_ui` PASS — scroll 禁可见滚动条，仅 mask 渐变 |
| Native | `WebViewDeflavor` + `install()` · strip 双击缩放 · **禁** `isTextInteractionEnabled=false` |
| 交互 | 无 panel `stopPropagation` · 无 `touchstart` 双敲守卫 · 无 eruda |

深读：[[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] · [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]

## 修复

1. **L0 回归**：补 `h5/src/styles/global.css` 基线段（或 `sync_h5_layout_contract` / legal kit 同步块），再 `npm run build:deploy`。
2. **Legal 滚动条**：删 `scrollbar-thumb` / `display:block`；保留 `mask-image` 底部渐变。
3. **Native**：确认 `{Prefix}WebViewDeflavor` 在 `AppDelegate` `install`；`HostController` 调 `patchWebView` + strip double-tap。
4. **交互**：删 veil/panel `stopPropagation`；`blockFastDoubleTap` 仅 `touchend`。
5. **OC/Swift 改动后** `xcodebuild` 模拟器复编。

## 提交信息

```
fix(h5): 补齐去风味 L0 与 WKWebView 交互

tap-highlight/scrollbar/safe-area/overflow-x；Legal mask 滚动；Native accessory 与双击缩放。
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 规范：[[h5-shell-pipeline/docs/H5去风味规范]]（业务仓路径）
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
