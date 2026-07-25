# Naiioo — Welcome / Legal UI 差异化与去风味滚动修复（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar`

## 背景

欢迎页隐私区与 Legal 弹窗与批次通用模板过于相似；后续验收又暴露欢迎页风味滚动条、Legal 未随深浅主题、Welcome card 与 hero 间距不当等问题。

## 1. Welcome 隐私区 — Salon Ledger Consent Pass

| 项 | 要点 |
|----|------|
| **问题** | 通用段落式 legal + `Agree & Continue`，与 Pawioo/流水线默认门闸视觉同质 |
| **方案** | 保留合规不变量（18+、checkbox、Legal 链、禁用 CTA、`welcome_accepted_v1`），改呈现为 Consent Pass |
| **结构** | kicker `Salon Ledger Consent` + 18+ 徽章 + 双 ticket（Privacy Vault / User Terms）+ STAMP 圆形 checkbox |
| **CTA** | `Open My Private Ledger` |
| **文件** | `zsnar_core.js` / `zsnar_render.js` `renderWelcome()`；`zsnar_baseline.css` consent-pass 样式；`本包视觉锁.json` `legalBlockStyle: lacquer-consent-pass` |
| **验收** | `audit_h5_welcome_canon.py` PASS |

## 2. Legal 弹窗 — Lacquer Docket

| 项 | 要点 |
|----|------|
| **问题** | 白底圆角文档卡，与批次 Legal Modal 模板同质 |
| **方案** | `c-zsnar-legal-card--docket`：金色 rail、kicker（Privacy Vault Docket / Salon Terms Docket）、章节竖线、圆形 close |
| **正文** | 仍走 `formatLegalBody` + `zsnar_legal_bundled.js`，不改协议源 |
| **验收** | `audit_h5_legal_ui.py` PASS |

## 3. Legal 深浅主题

| 项 | 要点 |
|----|------|
| **问题** | Docket 写死 `#161B22` 等深色值，浅色模式下弹窗仍呈 dark |
| **修复** | 新增 `--zsnar-legal-docket-*` token，`:root` 浅色 / `@media (prefers-color-scheme: dark)` 各一套；遮罩改回 `--zsnar-modal-scrim` |

## 4. 欢迎页风味滚动条（方案 A）

| 项 | 要点 |
|----|------|
| **根因** | Consent Pass 加高后 body 级纵向溢出；iOS WebView 滚动时露出系统滚动条 |
| **修复** | `.c-zsnar-welcome { height:100dvh; overflow:hidden }`；`.c-zsnar-welcome__card { flex:1; min-height:0; overflow-y:auto; scrollbar hidden }`；CTA 改 `flex-shrink:0` 非 sticky |

## 5. Welcome card 与 hero 间距

| 项 | 要点 |
|----|------|
| **问题** | `margin:-24px` 使 card 叠入 hero，「Naiioo」贴图过近 |
| **修复** | `margin:12px 16px 0` + 四角 `border-radius: lg` |

## 6. 全页滚动与 Store 弹层（续改）

| 项 | 要点 |
|----|------|
| **滚动** | `html/body/#zsnar-shell-root` 锁高 `overflow:hidden`；`.c-zsnar-page` 内滚 + 隐藏 scrollbar；chip/pinned 横向区同理 |
| **AppBar** | 默认实底 + outline，scroll-collapse 仍可用 |
| **Store** | `c-zsnar-sheet--store` + `__scroll` 内滚；圆形 close；`openStoreModal` + `popstate` 同步关闭 portal |
| **Flutter** | `WebKitWebViewController` 禁 vertical/horizontal scroll bar |
| **Seed** | Inspiration 种子数据补 `image` 字段指向压缩后 PNG |

## 已提交（本包 git）

- `3169836` feat(h5-ui): Welcome Consent Pass 与 Legal Docket 差异化
- `6391952` / `4fbe99d` chore(assets): 压缩 vault / retry 面板 PNG

## 验收清单

- [x] `audit_h5_welcome_canon.py`
- [x] `audit_h5_legal_ui.py`
- [x] `audit_h5_deflavor_baseline.py`
- [ ] 模拟器：Welcome 无系统滚动条；Legal 随 Light/Dark 切换；card 与 hero 间距正常

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
