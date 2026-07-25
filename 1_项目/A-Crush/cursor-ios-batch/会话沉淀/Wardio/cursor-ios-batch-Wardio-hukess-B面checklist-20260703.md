# hukess 会话 — Wardio B 面 checklist（2026-07-03）

## 触发

`/hukess-start` → Wardio 工作区跑 B 面 13 步检测；用户确认 #4/#6 无误后修复其余 ❌；`/hukess-end` 归档。

## 结论摘要

| 包 | 分支 | Step 10 | checklist 修复 commit | 索引 |
|----|------|---------|----------------------|------|
| Wardio | `【LanLin_Web_Swift_Q_Stage_17.3】/feature/ios_1.1.0_rename` | A 级·合格 `48ba4b0` | `db7e926` `ac6358f` `705507a` `b7deed3` | `1_项目/A-Crush/cursor-ios-batch/合包索引/Wardio-20260703-B面合包索引.md` |

## 初检 vs 修复

| # | 初检 | 处置 |
|---|------|------|
| 1–3,7–9,12 | ✅ | 无改 |
| 4,6 | ⏳ | 用户确认无误 |
| 5 | ❌ 丢 SystemBootTime | `db7e926` |
| 10 | ❌ 策略后同步切 root | `ac6358f` `wrduiWhenAttFlowFinished` |
| 11 | ✅ | `b7deed3` verify 空提交 |
| 13 | ❌ AppDelegate 文案/结构 | `705507a` |

## 可复用模式（Swift Q_Stage / 无 Core）

- **#10**：`WrduiBootuiSplashState.wrduiDismissuiReferenceSheet` 内 ATT 与 completion 并行 → 路由改 `WrduiHarmonyuiScoreModel.wrduiWhenAttFlowFinished`；ATT 与 `needsRegister` 解耦（FB 初始化仍可 gate）。
- **#10 B 面**：`WrduiLookuiArchiveManager.wrduiGroupuiCapsuleLooks` 须主线程 + `endEditing`（同 Fanioo/Runioy）。
- **#5**：B 面 PrivacyInfo 替换常见丢 A 面 `SystemBootTime` → diff `<原A面>` 补条目，勿只改 Tracking Domains。

## 生产信息（已核对）

- app/h5/im/log：`crateroot` / `deck-layer` / `dialog` / `lenslog` · `ceruleanvibe.fun`
- OneLink：`wardiotfm.onelink.me`

## 真机最小集（未在本会话执行）

删 App 重装 → 策略成功 ATT → Debug `进入A面了id=` → Coin Store 内购。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
