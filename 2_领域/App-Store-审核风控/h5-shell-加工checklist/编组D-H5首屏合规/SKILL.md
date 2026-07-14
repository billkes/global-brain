---
name: check-h5-shell-first-screen-bundle
description: >-
  带壳 H5 产包后加工 **编组 D（一体）**：Legal bundled + **全站禁 demo 灌数 CTA**
  （Welcome / Hub Import Demo 等）。建议同轮 commit。
---

# 编组 D · H5 首屏合规

> **本编组子项禁止拆开单独加工。**

## 编组目标（一次走完）

| 子项 | 产出 |
|------|------|
| 协议 Legal | MD → bundled · LegalOverlay · formatLegalBody |
| 全站禁 demo CTA | 无 Load demo / Import Demo / importDemo 等可见入口 |

---

## 协议 Legal

> **能力边界**：H5 协议**仅 bundled 静态**；`openLegal` HTTPS WebView **暂未接入**。

| 必须 | 禁止 |
|------|------|
| 根目录英文 Privacy / User Agreement `.md` | 主流程 HTTPS / file:// 协议 |
| `{prefix}_legal_bundled.ts` + LegalOverlay | Welcome 调 `openLegal` Bridge |

### 检测

```bash
ls <工作区>/*Privacy* <工作区>/*User*Agreement* 2>/dev/null
ls <工作区>/h5/src/legal/*_legal_bundled.ts 2>/dev/null
rg 'legal_bundled|LegalOverlay|openLegal' <工作区>/h5/src
rg "path:\s*['\"]/legal|router\.push.*'/legal'" <工作区>/h5/src --glob '*.{ts,vue}'
```

**Legal 展示方式（二选一，禁止混用）**

| 模式 | 必须 | 禁止 |
|------|------|------|
| **弹窗（默认）** | `LegalOverlay` + `legalDoc` 本地状态；Welcome/Settings `@close` 清空 | `router.push('/legal')` · `path: '/legal'` |
| **独立路由页** | 全页 Legal 视图，无 veil/dialog 弹层 markup | 同一文档既走路由又用 `LegalOverlay` 弹窗 |

流水线 gate：

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.sync_h5_legal_bundled import sync_h5_legal_bundled
from batch.h5_legal_ui import verify_h5_legal_ui, verify_h5_legal_view_mode
ws = Path('<工作区>')
sync_h5_legal_bundled(ws, write=False)
for i in verify_h5_legal_ui(ws):
    print('legal-ui:', i)
for i in verify_h5_legal_view_mode(ws):
    print('legal-view-mode:', i)
"
```

### 修复

1. 补齐英文 Privacy / User Agreement md
2. `sync_h5_legal_bundled.py` → `{prefix}_legal_bundled.ts`
3. Welcome / Settings → `LegalOverlay` 弹窗 + `legalDoc` ref（**默认，无 `/legal` 路由**）
4. `npm run build:deploy`

---

## 全站禁 demo 灌数 CTA

> **范围**：`h5/src/views/**` 全部路由，不限 Welcome。  
> 典型违规：**Hub「Import Demo Script」**、Welcome「Load demo plan」。

| 禁止（可见 UI / handler） | 允许 |
|---------------------------|------|
| `Import Demo` / `Import Demo Script` | 真实业务 CTA（New Plan、Continue 等） |
| `Load demo` / `Try sample` / `demo plan` | Hub 空态文案引导用户点主 CTA |
| `importDemo` / `loadDemo` / `showDemo` / `seedDemoData()` 绑定按钮 | `store/data.ts` 内 `demoPlan()` **仅测试/未导出给 UI** |

### 检测

```bash
rg -i 'importDemo|loadDemo|showDemo|seedDemoData\s*\(|Import Demo|Load demo|Try sample' \
  <工作区>/h5/src/views --glob '*.{vue,ts}'
```

流水线 gate（与 `dev.h5.gate` 同源）：

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_ui_copy import collect_h5_demo_cta_violations
for i in collect_h5_demo_cta_violations(Path('<工作区>')):
    print(i)
"
```

| 页面 | ❌ | ✅ |
|------|----|-----|
| Welcome | Load demo / showDemo | checkbox + Continue |
| Hub / Prepare | Import Demo Script 按钮 | 仅 New Plan 等主 CTA |
| Settings / 其它 Tab | 任何 demo 灌数按钮 | 无 |

### 修复

1. 删 `h5/src/views/**` 中所有 demo 按钮与 handler（含 Hub `importDemo`）
2. 跑 `sync_h5_page_scaffold`（Hub 模板已不含 Import Demo）
3. `npm run build:deploy`；复验 Welcome + Hub 首屏

---

## 提交信息（整组一条）

```
fix(h5-first-screen): Legal bundled + 全站移除 demo 灌数入口

- Privacy/User Agreement → legal_bundled + LegalOverlay
- 移除 Welcome/Hub 等 Import Demo、Load demo 等 CTA
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 参考：[[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]] · [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
