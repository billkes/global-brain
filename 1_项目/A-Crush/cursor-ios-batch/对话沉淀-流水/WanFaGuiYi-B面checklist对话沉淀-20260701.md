# WanFaGuiYi B 面 checklist 对话沉淀（2026-07-01）

> 来源：Treloo 合包仓 B 面 13 步 check + run.sh 与 checklist 分工梳理 + checklist 强化  
> 已上升：`2_领域/cursor-ios-batch-流水线/WanFaGuiYi-合包流水线与checklist分工.md`、`2_领域/App-Store-审核风控/b面合并checklist/*`

---

## 1. 策略结论（一句话）

**run.sh 负责把包做出来；checklist 在 Step 0–10 全部完成后，用 diff / 注释块 / 链路 / 人工域名，抓流水线盲点。**

---

## 2. Treloo 首次 B 面 check（2026-07-01）

**路径：** `WanFaGuiYi/a_side_packages/Treloo/Treloo/`  
**分支：** `【LanLin_Web_OC_R_Stage_18.4】/feature/ios_1.1.0_rename`  
**`<B面代码>`：** `ios/Runner/Treloo/`（无 `Core/`，**OC `.m`** role 目录）

| # | 初检 | 用户确认 / 修复 |
|---|------|----------------|
| 1 | ⚠️ Bonjour + 中文 LocalNetwork | ✅ 已修 `84fe188` |
| 2–3,7–8,12 | ✅ | — |
| 4–6 | ⏳ | 用户确认无问题 |
| 9 | ✅ | — |
| 10 | ⚠️ A 面先 changeRoot 再 ATT | ✅ 已修 `708b9b2` |
| 11 | ✅ Coin Store 进页 listen | — |
| 13 | ✅ AppDelegate.m `#ifdef DEBUG` | — |

**生产域名（Step 4 基线 `a2f150f`）：**  
`epoch` / `dock-canvas` / `notify-box` / `logrouter`.royalrise.beer  
PrivacyInfo：`royalrise.beer` · OneLink：`treloocjf.onelink.me`

完整索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Treloo-20260701-B面合包索引.md`

---

## 6. Petloo 首次 B 面 check（2026-07-01）

**路径：** `WanFaGuiYi/a_side_packages/Petloo/Petloo/`  
**分支：** `【LanLin_Web_OC_R_Stage_18.4】/feature/ios_1.1.0_rename`  
**`<B面代码>`：** `ios/Runner/Petloo/`（无 `Core/`，**OC `.m`** role 目录）  
**流水线：** 仅到 Step 8；Step 9/10 待跑

| # | 初检 | 用户确认 / 修复 |
|---|------|----------------|
| 1 | ❌ Bonjour + 中文 LocalNetwork | ✅ 已修 `d3cbdf1` |
| 2–3,7–9,11–13 | ✅ | — |
| 4–6 | ⏳ | 用户确认无问题 |
| 5 | ❌ 丢 SystemBootTime/DiskSpace/PerformanceData | ✅ 已修 `f21c562` |
| 10 | ❌ A 面先 changeRoot 再 ATT；B 面同步进 Web | ✅ 已修 `ecccbd8`（`ko_initTrackingWithDone:`） |

**生产域名（Step 4 基线 `ba17222`）：**  
`epoch` / `glow-view` / `cue-pipe` / `tracex`.sandrise.today  
PrivacyInfo：`sandrise.today` · OneLink：`petloojyn.onelink.me`

**修复 commit 链：** `d3cbdf1` → `f21c562` → `ecccbd8`

完整索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-B面合包索引.md`

---

## 7. Braoio 首次 B 面 check（2026-07-01）

**路径：** `WanFaGuiYi/a_side_packages/Braoio/Braoio/`  
**分支：** `【LanLin_Web_OC_R_Stage_18.4】/feature/ios_1.1.0_rename`  
**`<B面代码>`：** `ios/Runner/Braoio/`（无 `Core/`，**OC `.m`** role 目录）  
**流水线：** Step 0–10 已完成（`eccf8e5`）

| # | 初检 | 用户确认 / 修复 |
|---|------|----------------|
| 1 | ❌ Bonjour + 中文 LocalNetwork | ✅ 已修 `65c8e0f` |
| 2–3,7–9,11–13 | ✅ | — |
| 4–6 | ⏳ | 用户确认无问题 |
| 5 | ❌ 丢 A 面 UserDefaults/CA92.1 | ✅ 已修 `f11e76f` |
| 10 | ❌ A 面先 changeRoot 再 ATT；B 面同步进 Web | ✅ 已修 `38ae4c0`（`beginSplashAssetPreloadEpy:done:`） |

**生产域名（Step 4 基线 `dcd01ed`）：**  
`halomatrix` / `glowview` / `holler` / `flow-sink`.rubyrise.today  
PrivacyInfo：`rubyrise.today` · OneLink：`braoioxhk.onelink.me`

**修复 commit 链：** `65c8e0f` → `f11e76f` → `38ae4c0`

完整索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-B面合包索引.md`

---

## 3. run.sh 检查步骤对照（精华表）

| run 步骤 | 名称 | 与 checklist 关系 |
|----------|------|-------------------|
| 6 | 功能检查 | 自动修 ATS/版本/DWARF/IAP/ATT文案/OneLink写入/编译；**不** diff 原 A 面权限、**不**查 ATT 切 root |
| 10 | 最终整体检查 | A/B/C 分级；**不**检业务域名对错、**不**检 #12 环境标记；可能 **注入** IAP marker |
| 11（菜单） | 切换环境 | 与 checklist #12 **互补**（操作 vs 验证） |
| — | B 面 13 步 | **仅** Step 0–10 完成后执行 |

---

## 4. 本次 checklist 强化（已写入第二大脑）

| 改动 | 位置 |
|------|------|
| 前置假设 + 复核/增量表 + 阶段 0/ D | `b面合并checklist/SKILL.md` |
| #1 Debug 残留、#5 A 面 API diff、#9 加密后模式 | 各子 SKILL |
| #10 Step 5 切 root 顺序（Treloo 实案） | `10-ATT权限弹窗/SKILL.md` |
| #11 与 Step 10 禁止重复注入 marker | `11-内购监听/SKILL.md` |
| #12 19 项描述 + `.m/.h` | `12-环境切换标记/SKILL.md` |
| #13 OC 切 A 面多路径 | `13-切换A面DEBUG日志/SKILL.md` |
| B 面合包索引模版 | `B面合包索引模版.md` |

---

## 5. 跨项目可复用踩坑

1. **Step 6 带入 Flutter Debug 残留**：`NSBonjourServices` + `_dartobservatory`、中文 `NSLocalNetworkUsageDescription` → checklist #1 删或改。
2. **Step 5 替换 PrivacyInfo 丢 A 面条目**：`FileTimestamp`/`DiskSpace` 等 → checklist #5 从 `_original_a_side` 补回。
3. **ATT 与切 root 顺序**：策略成功分支须 **ATT done 回调后** 再 `changeRootViewController` / 进 Web（A/B 两路径都要查）。
4. **OC B 面**：`<B面代码>` 可能是 `.m` 非 Swift；#4/#12 rg 须含 `*.{swift,m,h}`。
5. **Step 8 后勿全仓 rg 域名/敏感字** → git Step 4 基线 + 明文区。
6. **Step 10 误改 #13**：自动修正可能把 AppDelegate `进入A面了id=` 改成 `userId:` → checklist #13 须恢复（Runioy `d0dea4d` → `fc29627`）。

---

## 8. Runioy B 面 check（2026-07-02）

**合包仓：** `WanFaGuiYi/a_side_packages/Runioy/Runioy/` · `*_rename`  
**`<B面代码>`：** `ios/Runner/Runioy/`（无 `Core/`，**OC `.m`**，前缀 `Fapon*`）

| # | 初检 | 修复 |
|---|------|------|
| 1 | ❌ Bonjour + 中文 LocalNetwork | ✅ `2021e82` |
| 4/6 | ⏳ | ✅ 人工核对 `sapphirerise.site` / `runioyvsw.onelink.me` |
| 10 | ❌ 先 changeRoot 再 ATT；B 面同步进 Web | ✅ `8cee4fe`（`faponToggleCheckpointCell:done:` 回调内路由） |
| 13 | ❌ Step 10 改掉 `进入A面了id=` | ✅ `fc29627` |

其余 #2–#9/#11/#12 初检即 ✅。完整索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-B面合包索引.md`

---

## 9. Inkloo（87-0702 · 2026-07-02）

**合包仓：** `WanFaGuiYi/a_side_packages/Inkloo/Inkloo/` · `*_rename`  
**`<B面代码>`：** `ios/Runner/Inkloo/`（无 `Core/`，**OC `.m`**，前缀 `Uy*`）

| # | 初检 | 修复 |
|---|------|------|
| 4/6 | ⏳ | ✅ 人工核对 `balmyglow.ink` / `inkloodjv.onelink.me` |
| 10 | ❌ A 面先 changeRoot 再 ATT；B 面同步进 Web | ✅ `e0740d1`（`uyObtainWelcomeScreenPj:done:` 回调内路由） |
| 13 | ❌ 仅有 `userId:` 无 `进入A面了id=` | ✅ `3f894a6` |

#1 初检即 ✅（无 Bonjour 残留）。其余 #2–#3/#5/#7–#9/#11/#12 初检即 ✅。完整索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-B面合包索引.md`

---

## 关联

| 主题 | 路径 |
|------|------|
| 流水线 vs checklist | `2_领域/cursor-ios-batch-流水线/WanFaGuiYi-合包流水线与checklist分工.md` |
| Treloo B 面 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Treloo-20260701-B面合包索引.md` |
| Petloo B 面 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-B面合包索引.md` |
| Braoio B 面 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-B面合包索引.md` |
| **Runioy B 面** | **`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-B面合包索引.md`** |
| **Inkloo B 面** | **`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-B面合包索引.md`** |
| Treloo A 面 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Treloo-20260630-A面修复索引.md` |
| 功能对齐索引 | `3_资源/项目功能对齐索引.md` |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
