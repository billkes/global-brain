---
name: check-h5-wkwebview-perf
description: >-
  带壳 H5 产包后加工 **编组 K**：WKWebView 真机性能与交互层叠专项。
  **模拟器通过不算过关**。首案事故：Rolioo 20260714 Tab 进不去/发烫/子页返回点不动。
  触发词：「真机性能」「Tab 卡顿」「点不动」「发烫」「keep-alive」「z-index 选图」。
---

# 编组 K · WKWebView 真机性能（⚠️ 引以为戒）

> **事故报告**：[[2_领域/App-Store-审核风控/h5-shell-事故报告-Rolioo-WKWebView性能-20260714]]  
> **规范**：`h5-shell-pipeline/docs/H5壳WKWebView性能与层叠规范.md`  
> **pitfalls**：[[2_领域/cursor-ios-batch-流水线/h5-wkwebview-perf-tab-modal-pitfalls-20260714]]

## 何时跑

- **编组 B** CDN prod 切完且真机能进 Hub 之后
- **编组 G** xcodebuild 之前或之后，**必须真机**跑本编组
- 凡 Hub 含 **≥20 格棋盘预览 DOM** 或 **≥3 Tab** — 本编组 **不可跳过**

推荐顺序中的位置：`… → J → **K** → E → F → G → 索引`

---

## A. 静态检测（加工机 · 5 分钟）

```bash
cd h5-shell-pipeline
cd <工作区>/h5 && npm run build:deploy

# 硬：去风味（含禁 audio controls）
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_deflavor_audit import collect_h5_deflavor_violations
for i in collect_h5_deflavor_violations(Path('<工作区>')):
    print(i)
"

# 软：性能/层叠警告
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_perf_audit import collect_h5_perf_warnings
for w in collect_h5_perf_warnings(Path('<工作区>')):
    print(w)
"

# 人工 rg（与 gate 互补）
rg 'mode="out-in"' <工作区>/h5/src/layouts
rg 'keep-alive' <工作区>/h5/src/App.vue <工作区>/h5/src/layouts
rg 'defineOptions.*TabLayout' <工作区>/h5/src/layouts
rg '--dnmrl-z-media' <工作区>/h5/src/styles/global.css
rg '<audio[^>]*controls' <工作区>/h5/src --glob '*.vue'     # 须 0
rg 'backdrop-filter' <工作区>/h5/src --glob '*.{vue,css}'  # Dock/TopBar 宜 0
rg 'animation:[^;]*infinite' <工作区>/h5/src/styles/ambient.css
```

### 静态判定表

| 检查项 | ❌ 违规 | ✅ 合格 |
|--------|---------|---------|
| Tab 过渡 | `mode="out-in"` 且大 DOM Tab | 无 `out-in` 或已 keep-alive |
| Tab 缓存 | 仅 Tab 内 keep-alive，无 App 级 | `App.vue` `include=['TabLayout']` + `defineOptions` |
| ambient | 功能页仍 infinite + blur | `:not(splash):not(welcome)` 静化 |
| z-index | 无 `--dnmrl-z-media` 或 media≤140 | media=200 > event=140 > sheet=130 |
| 音频 | 存在 `<audio controls>` | 仅 `AudioPlayer.vue` |
| backdrop | Dock/TopBar 仍有 blur | 实色渐变替代 |

---

## B. 真机路径复测（⚠️ 本编组核心 · 须勾选）

> 设备：真机 · CDN prod（或已上传之 `h5_site/{slug}/`）· Xcode Debug Run

| # | 路径 | 操作 | ❌ 事故态 | ✅ 合格 |
|---|------|------|-----------|---------|
| **K1** | Tab 切换 | Hub → Compare → More → Hub，各 3 次 | Compare 2s+ 无响应 / 发烫 | 第二次起近即时；机身无明显发热 |
| **K2** | 子页返回 | Hub → Board setup → 返回 | 返回后 **点不动** ≥2s | 返回后 **立即**可点 CTA / Tab |
| **K3** | Live 首进 | Start board → 进入 live | 首进 freeze >3s | 可接受短暂加载，可操作 Roll |
| **K4** | 选图层叠 | Live 挑战 → Snap photo / interaction | Take Photo 在卡片 **下** | 菜单 **完全盖住** challenge |
| **K5** | 弹层残留 | Compare 开 picker → 去 Store/Settings 再回 | 某页点不动 | 全程可点 |
| **K6** | 音频风味 | 录一段音 → 播放 | 系统 iOS audio 条 | 自定义品牌播放条 |
| **K7** | 长局（可选） | 连续 3 局 live | 越玩越卡/烫 | 体感稳定 |
| **K8** | 冷启动（联动 B） | 杀进程冷启 CDN | Load timeout 卡死 | 30s 内进 Splash/Hub |

**任一 K1–K6 失败 → 编组 K ❌，禁止完结。**

---

## C. 标准修复包（按事故编号）

| 事故 | 修复要点 | 参考文件 |
|------|----------|----------|
| K1 Tab | `keep-alive :max="3"`；去 `out-in`；ambient 静化 | `TabLayout.vue` `ambient.css` |
| K2 子页 | App 级 `keep-alive` TabLayout；`onActivated` refresh | `App.vue` `HubView.vue` |
| K3 Live | `hydrate()` → `nextTick` + `rAF` | `BoardLiveView.vue` |
| K4 层叠 | `--dnmrl-z-media: 200` | `global.css` |
| K5 弹层 | `onDeactivated` 关 picker/sheet/overlay | `ListView` `ChallengeMomentCapture` `BoardLiveView` |
| K6 音频 | `AudioPlayer.vue` + 禁 controls | `h5_deflavor_audit` |
| K7 合成 | 去 Dock/TopBar `backdrop-filter` | `preview-tabs.css` |
| K8 CDN | 30s provisional · -999 · 见编组 B/G | Swift `WebShellViewModel` |

---

## D. 加工索引填写

编组 K 结论写入 [[H5壳加工索引模版]]：

- 编组表增加 **K WKWebView 真机性能** 行
- 完结确认勾选：K1–K6 真机路径

---

## 提交信息

```
perf(h5): WKWebView 真机 Tab/子页性能与弹层层叠

keep-alive TabLayout、ambient 静化、z-index 阶梯、onDeactivated 清弹层。
```

或拆分：

```
perf(h5): Tab keep-alive 与 ambient 静化
fix(h5): 弹层 z-index 与 onDeactivated 清理
feat(h5): 自定义 AudioPlayer
```

---

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 事故报告：[[2_领域/App-Store-审核风控/h5-shell-事故报告-Rolioo-WKWebView性能-20260714]]
- 联动：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL]] · [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组G-xcodebuild编译/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
