---
name: check-h5-shell-first-screen-bundle
description: >-
  带壳 H5 产包后加工 **编组 D（一体）**：Legal **在线 URL 外跳浏览器** + **全站禁 demo 灌数 CTA**
  + **Welcome 非模板**。建议同轮 commit。
---

# 编组 D · H5 首屏合规

> **本编组子项禁止拆开单独加工。**

## 编组目标（一次走完）

| 子项 | 产出 |
|------|------|
| 协议 Legal | **在线 HTTPS URL** · 点击 **系统浏览器**打开 · 根目录 Agreement md 为文档产物 |
| 全站禁 demo CTA | 无 Load demo / Import Demo / importDemo 等可见入口 |
| Welcome 可用性 | 三屏非模板；关键交互可见；色与主题不突兀 |

---

## 协议 Legal（在线 + 外跳 · 20260721）

> **现行（Palioy / Somaoo）**：替换为产品提供的在线 Privacy / Terms 链接；点击后 **App 外系统浏览器**阅读。  
> 对齐 A 面：[[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]]。  
> 根目录 `*Privacy*Agreement*.md` / `*User*Agreement*.md` 仍为**文档产物**（可含 link），**不**再作为 App 内主阅读源。

| 必须 | 禁止 |
|------|------|
| Welcome / Settings 协议入口指向 **可访问 HTTPS** | 臆造 URL；模板域未替换 |
| 点击 → Native `openURL` / Bridge 开 **外部 Safari** | App 内 WKWebView / `LegalOverlay` 塞全文当主路径 |
| 隐私与用户协议 URL **分开**（非用户明确要求相同） | 两条链同一地址却未确认 |

### 检测

```bash
ls <工作区>/*Privacy* <工作区>/*User*Agreement* 2>/dev/null
rg -n 'privacy|terms|legal|Agreement|docs\.google|http' <工作区>/h5/src --glob '*{legal,Welcome,Settings,Store}*' 
rg 'openURL|openExternal|SFSafari|UIApplication\.shared\.open|bridgeCall.*open' <工作区> --glob '*.{ts,vue,swift,m}'
rg 'LegalOverlay|legal_bundled|loadHtmlString' <工作区>/h5/src && echo WARN_prefer_external
```

| 检查 | ❌ | ✅ |
|------|----|----|
| URL | 占位 / 打不开 / 未替换 | 用户提供的在线文档可打开 |
| 打开方式 | App 内 WebView / 仅本地 MD Overlay | **系统浏览器** |
| 入口 | Welcome 或 Settings 缺一 | 两处均可点到对应协议 |

### 修复

1. 写入用户提供的 Privacy / Terms HTTPS（常量或登记字段）
2. Welcome / Settings 点击 → Bridge / `openURL` 外跳
3. 若仍保留 `legal_bundled` / Overlay：仅作离线兜底或删除，**不得**挡外跳主路径
4. `npm run build:deploy`；真机点协议验跳出 App

---

## Welcome 可用性（非模板）

| ❌ | ✅ |
|----|----|
| 三屏文案/色块模板感；屏间色突兀 | 贴合主题 motif；屏间过渡自然 |
| 关键交互（滑块/手势演示）不可见、用户不会滑 | 交互控件对比度足够、首屏可发现 |
| 仅堆品牌口号无产品信息 | 每屏一个重点：做什么 / 怎么用 / 为何留下 |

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
fix(h5-first-screen): Legal 在线外跳 + 全站移除 demo + Welcome 可用性

- Privacy/Terms HTTPS → 系统浏览器打开
- 移除 Welcome/Hub 等 Import Demo、Load demo 等 CTA
- Welcome 三屏非模板、关键交互可见
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 参考：[[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]] · [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
