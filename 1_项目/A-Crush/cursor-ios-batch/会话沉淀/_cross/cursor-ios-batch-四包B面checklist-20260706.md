# hukess 会话 — Nailoo / Ordiio / Paiooi / Swaioo B 面 checklist（2026-07-06）

## 触发

`/hukess-start` → 工作区四包（`WanFaGuiYi/a_side_packages/<包>/<包>/`）按 B 面 13 步 checklist 初检；用户确认 #4/#5/#6 无误；其余项修复后 `/hukess-end` 落盘。

## 包概况

| 项目 | B 面类型 | 分支 | 流水线 |
|------|----------|------|--------|
| Nailoo | Pro Swift（`ios/Runner/Nailoo/Core/`） | `feature/ios_1.1.0_rename` | 止于 Step 8 |
| Ordiio | Pro Swift | 同上 | 止于 Step 8 |
| Paiooi | Swift R（无 Core） | 同上 | 止于 Step 8 |
| Swaioo | OC R | 同上 | 止于 Step 8 |

生产域名（#4 用户确认 ✅，未改）：

| 包 | 四域前缀 | 主域 | OneLink |
|----|----------|------|---------|
| Nailoo | cellar / maskview / whirl / logspool | `.blushheart.info` | `nailoojbp.onelink.me` |
| Ordiio | flare / screener / pylon / snapshot | `.brightsoul.info` | `ordiiolpm.onelink.me` |
| Paiooi | glide / flickui / mux-service / logrouter | `.halcyonstream.uno` | `paiooisel.onelink.me` |
| Swaioo | crate-node / nest-ui / buzzgate / scrivan | `.blossomcore.ink` | `swaioocbu.onelink.me` |

## 初检 vs 修复

| # | 项 | 初检 | 修复 |
|---|-----|------|------|
| 1 | 权限 / Bonjour | Paiooi ❌（`_dartVmService._tcp` + LocalNetwork） | 删 Bonjour + LocalNetwork；**勿误删** `NSMicrophoneUsageDescription` |
| 4/5/6 | 域名 / OneLink / 混淆表 | 四包 ✅（用户确认） | 无 |
| 10 | ATT 先于切页 | 四包 ❌ | 见下表 commit |
| 12 | `[TEST]` 计数 | Nailoo/Ordiio ⚠️（20）；Swaioo ⚠️（API 注释重复） | 删嵌套/重复标记 |
| 13 | `进入A面了id=` DEBUG | Nailoo/Ordiio/Paiooi ❌；Swaioo ✅ | AppDelegate 补日志 + 主线程 `endEditing` |

#2/#3/#7/#8/#9/#11 四包初检 ✅，未改。

## Commits（一项一 commit）

| 包 | #10 ATT | #12 标记 | #13 DEBUG | #1 权限 |
|----|---------|----------|-----------|---------|
| Nailoo | `e467320` | `63d82ea` | `7caf39c` | — |
| Ordiio | `ff1cf4a` | `7707986` | `b21591c` | — |
| Paiooi | `b7cdb71` | — | `56e07a7` | `0850e8f` |
| Swaioo | `9081f1f` | `efbe62c` | （已有） | — |

## 修复要点

### #10 ATT 门控

- **Pro Swift（Nailoo/Ordiio）**：`KoR5BD_1` / `KoR672_0` 增 `ko_ensureAttRequested` + `ko_whenAttFlowFinished`；策略成功即触发 ATT；切 A/B 面、进 Web 均 `ko_whenAttFlowFinished { … }`。
- **Swift R（Paiooi）**：`KoAdjustService` 门控；`KoConfigService` 策略成功即 ATT；`KoLoginViewController` 等 ATT 再切页；`KoAnalyticsService.ko_register` 仅 FB。
- **OC R（Swaioo）**：`KoPortalCtrl.m` 新增 `ko_initTrackingWithDone:`；Flutter/Web 路由在 ATT 回调内 `changeRoot`；`AppDelegate.m` 主线程 `endEditing`。

### #12 环境标记

- Nailoo/Ordiio：`KoRE06_2.swift` 内 `bundleId.isEmpty` 分支嵌套重复「包名」四行块 → 删内层，grep `[TEST]` 19。
- Swaioo：`KoNetGate.m` 重复「API: 获取应用配置」`[TEST]/[PROD]` 注释 → 删重复块。

### #13 DEBUG 切 A 面日志

- Swift 三包：`AppDelegate.swift` 补 `#if DEBUG` + `print("进入A面了id=\(id)")` + 主线程 `endEditing`。
- Swaioo：原已符合，未改 pbxproj（`SWIFT_ACTIVE_COMPILATION_CONDITIONS` 为 `$(inherited) DEBUG`）。

## 待办（未在本会话执行）

1. Step 9–10：四包仅到 Step 8，需跑混淆与终检。
2. 真机：删 App 重装 → ATT → Debug 看 `进入A面了id=` → Coin Store IAP。
3. Push Codeup：commits 仅在本地。

## 可复用模式

- Pro Swift ATT 与 Bakioo bootstrap 模式不同：勿在策略回调里直接 `changeRoot`，统一走 `ko_whenAttFlowFinished`。
- Paiooi `Info.plist` 编辑时曾把 `NSMicrophoneUsageDescription` 误写成 `NSCameraUsageDescription` 重复项 → 改权限后对照 Apple 键名逐条核对。
- OC `#12` 重复不限于「包名」，API 描述注释块也会撑高 grep 计数。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-四包B面批次]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包人工对齐-20260706]]
- Checklist：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 踩坑：[[2_领域/iOS-Flutter-开发/iOS-KoAst-Swift-pitfalls]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
