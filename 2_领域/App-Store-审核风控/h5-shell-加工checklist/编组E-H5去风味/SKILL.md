---
name: check-h5-deflavor
description: >-
  带壳 H5 产包后加工 **编组 E**：H5 L0 去网页味 + **全站滚动区禁可见滚动条** + Native WKWebView 去风味 +
  交互 pitfalls（stopPropagation / 双击 / accessory）+ **自定义音频 / 弹层层叠**。
  碰到违规即修。
---

# 编组 E · H5 去风味

> 《H5去风味规范.md》§4 · 流水线 `collect_h5_deflavor_violations` · brain `h5-deflavor-interaction-pitfalls-20260707`

> **滚动条范围**：**凡出现滚动的区域**（列表、表单、Modal/Sheet、Legal、Store、Settings、Hub 等）均须去网页味 — **禁止可见系统滚动条**；不只 Legal 一页。

> **性能/层叠（20260714 Rolioo）**：另见 [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-perf-tab-modal-pitfalls-20260714]] · 流水线《H5壳WKWebView性能与层叠规范》— 编组 E 负责 **音频去风味**；层叠 z-index 与编组 G 真机复测联动。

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
rg '<audio[^>]*controls' <工作区>/h5/src --glob '*.vue'          # 须 0 命中 → 用 AudioPlayer
rg 'backdrop-filter' <工作区>/h5/src --glob '*.{vue,css}'        # Dock/TopBar 宜 0；遮罩改实色 rgba
rg 'z-index:\s*1[34]0' <工作区>/h5/src                           # 须有 --dnmrl-z-media 且 media>event
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_perf_audit import collect_h5_perf_warnings
for w in collect_h5_perf_warnings(Path('<工作区>')): print(w)
"
```

判定：

| 层 | 要求 |
|----|------|
| H5 L0 | tap-highlight 透明 · **全局** `::-webkit-scrollbar { display: none }` · user-select（input 除外）· safe-area · viewport-fit=cover |
| H5 源码 | `html/body { overflow-x: hidden }` · `-webkit-text-size-adjust: 100%` |
| **音频** | **禁** `<audio controls>` · 自定义 `AudioPlayer`（隐藏原生 + 品牌播放条） |
| **层叠** | `--dnmrl-z-media`(200) **>** `--dnmrl-z-event`(140) · MediaSourceSheet 在 challenge 之上 |
| **全站滚动区** | 任意 `overflow-y: auto/scroll` 容器（Legal / 列表 / Modal / Store 等）**禁** `scrollbar-thumb`、**禁** `::-webkit-scrollbar { display: block }`；可滚动但**不可见**系统滚动条 |
| Legal（子集） | `verify_h5_legal_ui` PASS — 长文滚动仅 mask 渐变，不单独开网页滚动条样式 |
| Native | `WebViewDeflavor` + `install()` · `scrollView.showsVerticalScrollIndicator = false` · strip 双击缩放 · **禁** `isTextInteractionEnabled=false` |
| 交互 | 无 panel `stopPropagation` · 无 `touchstart` 双敲守卫 · 无 eruda |

**滚动条自检（逐屏）**：Settings / Hub 列表 / Legal / Store ticket rail / 表单 Sheet — 冷启动后纵向滑动，**不得**露出 iOS 网页式滚动条或 `scrollbar-thumb` 色块。

### 录音可回放 + 底栏安全区（Palioy / Somaoo · 20260721）

| 检查 | ❌ | ✅ |
|------|----|----|
| 录音回放 | 录完无法播放 / err -50 / 仅有录无听 | 录完可点播；优先 **原生录音** 链路；AudioPlayer 可听 |
| 麦克风权限 | 触发 Xcode 断点 / 无 UsageDescription / 有 key 无入口 | 权限文案齐 + 入口能走完授权→录音→回放 |
| 底栏贴边 | 列表滚到底贴死 Dock；Sheet 无左右边距、无底部 safe-area | `padding-bottom: calc(dock + safe-area)`；弹窗有水平 margin + 底 inset |

```bash
rg 'AudioPlayer|MediaRecorder|AVAudioRecorder|startRecord|playRecord' <工作区>/h5/src --glob '*.{vue,ts}'
rg 'NSMicrophoneUsageDescription' <工作区> --glob '**/Info.plist'
rg 'safe-area-inset-bottom|padding-bottom.*dock|--.*-dock|pb-safe' <工作区>/h5/src --glob '*.{vue,css}'
```

对照：[[2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL]]

深读：[[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] · [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]

## 修复

1. **L0 回归**：补 `h5/src/styles/global.css` 基线段（或 `sync_h5_layout_contract` / legal kit 同步块），确保 **全局** `::-webkit-scrollbar { display: none; width: 0; height: 0; }`，再 `npm run build:deploy`。
2. **全站滚动条**：扫 `h5/src/views/**`、`components/**`、scoped CSS — 删所有 `scrollbar-thumb` / `::-webkit-scrollbar { display: block }` / 可见 track 样式；**Legal 只是其中之一**，列表 Modal 等同理。
3. **Legal 长文**（若有）：保留 `mask-image` 底部渐变暗示可滚；勿为 Legal 单独「开」网页滚动条。
4. **Native**：确认 `{Prefix}WebViewDeflavor` 在 `AppDelegate` `install`；`HostController` 调 `patchWebView` + strip double-tap；`WKScrollView` 关 `showsVerticalScrollIndicator` / `showsHorizontalScrollIndicator`。
5. **交互**：删 veil/panel `stopPropagation`；`blockFastDoubleTap` 仅 `touchend`。
6. **音频**：`<audio>` 改 `AudioPlayer.vue`；`audioPlayerSession` 互斥播放；**录完必须可回放**（真机验一遍）。
7. **层叠**：`global.css` 定义 `--dnmrl-z-*`；`media-sheet` 高于 `event-veil`。
8. **安全区**：主列表 / Modal / Sheet 补齐底栏与 `safe-area-inset-*`，禁止贴死 Dock。
9. **OC/Swift 改动后** `xcodebuild` 模拟器复编；复测各滚动屏 + 挑战内选图层级。

## 提交信息

```
fix(h5): 补齐去风味 L0 与 WKWebView 交互

tap-highlight/全局 scrollbar/safe-area/overflow-x；全站滚动区禁可见滚动条；Native accessory 与双击缩放。
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 规范：[[h5-shell-pipeline/docs/H5去风味规范]]（业务仓路径）
- 性能/层叠：[[h5-shell-pipeline/docs/H5壳WKWebView性能与层叠规范]]
- pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-wkwebview-perf-tab-modal-pitfalls-20260714]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
