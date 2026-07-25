# Stoioo — Passcode 页美化 · 生成动效 · Evidence ledger 局部刷新（2026-07-08）

> 活跃包 · S11 Scene Passcode · `#/sessions/:id/passcode`

## 背景

Passcode 页原为单行 monospace + 内联三按钮；Generate 瞬间替换文本无动效。美化后 Save 写入 `store.passcodes` 但 Evidence ledger 不更新。

## 1. 页面美化（Scene Vault Seal）

| 区域 | 实现 |
|------|------|
| Hero | `.c-rvszp-passcode-vault`：锁图标 + kicker `Scene access` + 8 格 cell |
| 操作 | `.c-rvszp-passcode-actions` 居中 Generate / Save / Copy |
| 历史 | `.c-rvszp-passcode-ledger` Evidence ledger + dot + monospace code |
| 布局 | grid `flex-wrap:nowrap` 防第 8 格换行 |

**视觉锁**：`passcodeSpec.layoutVariant=scene-vault-seal` · `revealMotion=stagger-scramble`

## 2. 生成动效

- `animatePasscodeReveal(finalCode)`：逐格 70ms 错开 + 140ms scramble → `--locked`
- 动画中 `passcodeAnimBusy` 禁用 Generate / Save / Copy；保留 400ms debounce
- **局部 DOM**，不 `router.dispatch()`（避免丢焦点）

## 3. Save 后 ledger 不更新 — 修复

**根因**：`save-passcode` 仅 `store.passcodes=arr` + snack，未 patch 列表 DOM。

**修复**：
- `passcodeLedgerHtml(sessionId)` 统一 ledger  markup（`#rvszp-pass-ledger`）
- `refreshPasscodeLedger(sessionId)`：replace / insertAdjacentHTML / remove
- `savePasscode(sessionId)` 持久化后调用 refresh

与 pitfalls §5 同原则：**同页数据变更用局部 patch，勿 full dispatch**。

## 改动文件

| 文件 | 要点 |
|------|------|
| `rvszp_entry.htm` | CSS vault/cell/ledger；`animatePasscodeReveal`；`savePasscode` / `refreshPasscodeLedger` |
| `本包视觉锁.json` | `passcodeSpec` |

## 验收

- [ ] Generate：8 格 stagger scramble 落定
- [ ] Save：Evidence ledger 立即出现新 code（首条 save 时创建 ledger 容器）
- [ ] 8 格单行不换行

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §5
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
