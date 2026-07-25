---
name: check-flutter-demo-mock
description: >-
  A 面研发 check 第 5 步（演示/截图专用）：检测并维护单个 Flutter 工具包的 demo_mock 演示数据包。
  含 JSON vault、user_media 占位图、manifest、generate_media.py / import_demo.py（支持多模拟器 list/--udid）；
  通过脚本灌入 iOS 模拟器 Documents，不进 Release、不改业务读写逻辑。
  当用户提到「demo mock」「演示 mock」「演示数据」「上架截图占位」「demo_mock」
  「import_demo」「ROUTE_DEMO_PLAN 截图」「demo_mock 多开」「多个模拟器」「import_demo 选模拟器」
  「simctl udid」时使用。
---

# 05 Flutter 演示 Mock

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

与 #03 图片资源对齐的区别：

| | #03 assets | 本步 demo_mock |
|--|------------|----------------|
| 用途 | App 内 UI 静态图（`Image.asset`） | 用户附件展示（相机/相册写入 Documents） |
| 路径 | `assets/...` | `Documents/user_media/photos/...` |
| 进包 | pubspec 声明 | **不**进 pubspec；录屏前脚本导入 |

与 `ROUTE_DEMO_PLAN.md`：文案/字段对齐该文档「演示填写文案」；**不做表单预填**；上架截图跳过空表单页即可。

## 硬性规范

| 禁止 | 必须 |
|------|------|
| Release / Profile 自动灌 mock | 仅 `demo_mock/import_demo.py import` 手动导入 |
| mock 图写 `assets/...` 路径 | JSON 用相对路径 `user_media/photos/mock_*.png` |
| 改 Gateway 分叉「是否 demo」 | 与正常用户数据同一套 load/save |
| 四张占位图 `cp` 同一张 | 每张不同 label / 色值（`manifest.placeholders`） |
| 列表页 mock 仅 1–2 条 | **有列表展示的 vault 须 3–5 条**（Silk Folio / 会话列表 / 日志流等） |
| 占位图水印写 `DEMO` | 脚本生成 **ERROR BUILD** 水印图 |
| `get_app_container booted` 硬编码 | 解析 booted 列表后传 **UDID** |
| 多开时静默选第一台 | 交互编号选择，或 `--udid` 显式指定 |

## 检测

### Step 1: 是否需要 demo_mock

```bash
rg 'user_media|ImagePicker|pickImage|documentPaths|PhotoPath|resolveMedia|resolveFeMedia|resolveFile' \
  <项目>/lib --glob '*.dart' -l | head
```

无用户媒体附件能力 → **N/A**，跳过本步。

### Step 2: 目录与 manifest

```bash
test -d <项目>/demo_mock && test -f <项目>/demo_mock/manifest.json
test -f <项目>/demo_mock/generate_media.py
test -f <项目>/demo_mock/import_demo.py
```

### Step 3: 自动校验（推荐）

```bash
# 传 Flutter 工程根（含 pubspec.yaml），勿传 demo_mock/ 子目录
python3 demo_mock/audit_demo_mock.py <项目>
# 或本技能 canonical 脚本：
python3 scripts/audit_demo_mock.py <项目>
```

脚本路径：项目内 `demo_mock/audit_demo_mock.py` 或本技能目录 `05-Flutter演示mock/scripts/audit_demo_mock.py`。退出码 `0`=完整，`1`=有问题，**`2`=路径非 Flutter 工程根**（常见误：`audit_demo_mock.py demo_mock/`）。

### Step 4: 对照 ROUTE_DEMO_PLAN（若有）

```bash
test -f <项目>/ROUTE_DEMO_PLAN.md && rg '素材搜索关键词|演示填写' <项目>/ROUTE_DEMO_PLAN.md
```

| 情况 | 判定 |
|------|------|
| 无 `demo_mock/` | ❌ 需脚手架 |
| `copy` 源文件缺失 | ❌ |
| `placeholders` PNG 未生成 | ❌ 跑 `generate_media.py` |
| `generate_media.py` 仍写 `DEMO` 水印 | ❌ 须升级为 ERROR BUILD 版 |
| JSON 引用的 `user_media/...` 不在 `copy` 清单 | ❌ |
| `import_demo.py` 仍含 `get_app_container ... booted` | ❌ 须升级多模拟器版 |
| 无 `--udid` / 无 `list` action / 无 booted 解析 | ❌ |
| 有 ROUTE_DEMO_PLAN 但 mock 文案明显不一致 | ⚠️ 建议对齐 |

### Step 5: 手工 grep import_demo（可选）

```bash
rg 'get_app_container.*booted' <项目>/demo_mock/import_demo.py
rg 'list_booted_simulators|--udid|"list"' <项目>/demo_mock/import_demo.py
```

### 判定输出

```
| 类型 | 状态 |
|------|------|
| demo_mock 目录 | ✅/❌ |
| 占位 PNG | ✅/❌ |
| JSON ↔ 媒体路径 | ✅/❌ |
| import_demo 多模拟器 | ✅/❌/N/A |
```

## 修复

### 1. 脚手架（无 demo_mock 时）

在 `<项目>/demo_mock/` 创建：

```
demo_mock/
  manifest.json
  README.md
  generate_media.py    # 从本技能 scripts/generate_media.py 复制
  import_demo.py     # 从本技能 scripts/import_demo.py 复制
  json/                # vault 文件名对齐 *AppConstants* / *JsonStore*
  media/user_media/photos/
```

`manifest.json` 最小字段：

- `appName`、`bundleId`（读 `<ios>/Runner.xcodeproj/project.pbxproj` 的 `PRODUCT_BUNDLE_IDENTIFIER`）
- **`preferencesKeyPrefix`: `"flutter."`**（见下节「shared_preferences 前缀」；旧 manifest 无此字段时 import 脚本默认补 `flutter.`）
- `sharedPreferences`：至少 `welcomeAccepted: true`、`free_remaining_v1: 3`；Claiyy 加 `daily_focus_case_id_v1` + `daily_focus_date_v1: "{{TODAY}}"`
- **`sharedPreferences` 值占位符**：`"{{TODAY}}"` / `"{{YESTERDAY}}"` / `"{{DAYS_AGO:N}}"` / `"{{FILE:json/xxx.json}}"`（由 canonical `import_demo.py` 在 import 时替换；`FILE` 内也可含日期占位符）
- `copy`：每条 `{from, to}`，`from` 通常为 `media/user_media/photos/mock_*.png`（**勿**从 `assets/` 拷真图进 Documents）；`to` 为 Documents 相对路径
- `removeOnClear` / `clearPreferences`：对齐 ROUTE_DEMO_PLAN「重置状态」
- `placeholders`：`{file, label, rgb}` 供 `generate_media.py` 生成 1024×1024 **ERROR BUILD** 水印 PNG

JSON 字段名必须与现有 Entity `fromJson` 一致（读 `<项目>/lib` 对应 record 类）。

`import_demo.py` 须支持多 booted 模拟器（旧版 `get_app_container booted` 会误写错误设备）：

```bash
cp <技能目录>/05-Flutter演示mock/scripts/generate_media.py <项目>/demo_mock/generate_media.py
cp <技能目录>/05-Flutter演示mock/scripts/import_demo.py <项目>/demo_mock/import_demo.py
```

参考实现：[scripts/generate_media.py](scripts/generate_media.py)、[scripts/import_demo.py](scripts/import_demo.py)

### 2. 生成占位图

```bash
cd <项目>/demo_mock && python3 generate_media.py
```

依赖 Pillow；每张 1024×1024，主水印 **ERROR BUILD** + 副标题 `label`，**不压缩**。

### 3. 导入模拟器（本地截图）

```bash
# 目标 App 已安装并至少跑过一次
cd <项目>/demo_mock
python3 import_demo.py list              # 可选：查看 booted 模拟器
python3 import_demo.py import            # 脚本内自动 terminate + flush cfprefsd
python3 import_demo.py import --udid <UDID>
```

**冷启动**：从 **Simulator 主屏幕点 App 图标**（勿 IDE Hot Restart / 勿 import 后再 `flutter run`）。  
四包若共用同一 `bundleId`，模拟器**同时只装一个**。

**import 后仍空态排查**：

| 步骤 | 命令 / 动作 |
|------|-------------|
| 1 | `plutil -p "$(xcrun simctl get_app_container <UDID> <bundleId> data)/Library/Preferences/<bundleId>.plist" \| rg flutter\.teqpe\|flutter\.coin` — import 后应见 vault 键 |
| 2 | 若 import 后有键、冷启动后只剩 `welcomeAccepted` → App 前台 import 或 cfprefsd 缓存；用 canonical `import_demo.py`（含 terminate + cfprefsd） |
| 3 | 冷启动后仍空 → 确认未 Hot Restart |

在 `demo_mock/README.md`「快速使用」中补充：

```bash
python3 import_demo.py list
python3 import_demo.py import
python3 import_demo.py import --udid <UDID>
python3 import_demo.py clear --udid <UDID>
# 从 Simulator 图标冷启动
```

### 4. 清除（回正常空态）

```bash
cd <项目>/demo_mock && python3 import_demo.py clear
# 多开时：python3 import_demo.py clear --udid <UDID>
```

或删 App 重装。

### 5. 验证

```bash
python3 scripts/audit_demo_mock.py <项目>
cd <项目>/demo_mock && python3 import_demo.py list
```

多开场景：boot 两个 Simulator → `import_demo.py import` → 应出现编号菜单。

## shared_preferences 前缀（iOS / 跨项目）

| 项 | 说明 |
|----|------|
| **现象** | `import_demo.py import` 成功，Documents 媒体正常，但 App 仍空态（欢迎页未跳过、vault 无数据、免费次数未写入） |
| **根因** | Flutter `shared_preferences` 在 **iOS** 写入 `Library/Preferences/<bundleId>.plist` 时，实际 key 为 **`flutter.<logicalKey>`**；旧版 `import_demo.py` 直接写无前缀 key（如 `welcomeAccepted`），App 读 `flutter.welcomeAccepted` → 读不到 |
| **修复** | ① `manifest.json` 加 `"preferencesKeyPrefix": "flutter."`；② `import_demo.py` / `clear` 写 prefs 时对 logical key 加前缀，import 时顺带 `pop` 旧无前缀 key；③ `clearPreferences` 同时清除 prefixed + 无前缀 key |
| **适用** | 所有用 `shared_preferences` 存 mock 状态的 Flutter 包（Nibioy / **Annioo 已修**；Slidoo / Quotoo 等旧脚本待同步） |
| **验证后仍空态** | **Hot Restart 无效**——prefs 在原生层，须**完全杀 App 再冷启动**（非 Hot Restart / 非仅重跑 `flutter run`） |
| **import 后仍空态（prefs 被冲掉）** | App 前台或 `flutter run` 附着时 import → **内存 prefs 回写覆盖** vault 键；`import_demo.py` 须在 import/clear 前 **`simctl terminate`**，写 plist 后 **`killall cfprefsd`**，再从 Simulator 图标冷启动 |

**排查**（模拟器容器）：

```bash
# 替换 <UDID> <bundleId>
plutil -p "$(xcrun simctl get_app_container <UDID> <bundleId> data)/Library/Preferences/<bundleId>.plist" | rg 'flutter\.|welcomeAccepted|couple_atlas'
```

应看到 **`flutter.welcomeAccepted`**、**`flutter.couple_atlas_v1`** 等带前缀 key，而非裸 `welcomeAccepted` / `couple_atlas_v1`。

**Knitio 案例**（87-0630，2026-06-30）：pattern 列表存 **`patterns_v1`**（SharedPreferences JSON 串，非 Documents vault）；WIP 图走 **`placeholders` → `generate_media.py` → `copy` → `wipPhotos`**；上架截图文案见 `{App}/demo_mock/ROUTE_DEMO_PLAN.md`。Commits：`f0f6c18`（Knitio-Flutter）、`46e49aa`（A-Crush import/scaffold）。

**参考实现**：本技能 `scripts/import_demo.py`（含 `terminate_app` / `flush_prefs_daemon` / `prefs_key_prefix` / `{{FILE}}` 紧凑 JSON / `{{DAYS_AGO:N}}`）；批次 Nibioy / Annioy / Knitio / **Petloo（87-0701）** `demo_mock/import_demo.py`。

**Petloo 标准流程**（87-0701）：

```bash
cd Petloo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# Simulator 图标冷启动（勿 flutter run）
```

- manifest：`preferencesKeyPrefix: "flutter."`；vault keys `teqpe_pets_v1` / `teqpe_moments_v1` / `teqpe_collage_v1` 均 `{{FILE:json/*.json}}`
- **5 moments**（4 图 + 1 条 2025 用于 Compare）· 2 pets · collage 4 pin
- 截图金额：`coin_balance: 25`、`free_remaining_v1: 2`
- **无效果根因**：App 前台 / `flutter run` 附着时 import → plist 写入成功但冷启动后 `teqpe_*` 被冲掉；canonical 脚本已加 terminate + cfprefsd

## 各包截图位（参考）

| 包 | JSON | 占位图字段 | 截图页 |
|----|------|------------|--------|
| Claiyy | `claim_vault_v1.json` | `documentPaths` | Claim Detail Documents、Vault Mosaic |
| Reioyy | `reptile_profiles.json` + `shed_cycles.json` | `habitatPhoto`, `shedPhoto` | Shed Gauge、Cycle Detail |
| Skiioy | `tea_skills_vault.json` | `credentialFePhotoPath` | Skill Detail、Cert Scroll |
| Vinioo | `outfit_chips_v1.json` + `outfit_checkins_v1.json` | `referencePhotoPath`, `mirrorPhotoPath` | Chip 参考图、Check-in / Mosaic |
| **Knitio** | **`patterns_v1`（prefs JSON 串）** | **`wipPhotos`** → `user_media/photos/mock_*.png` | Stitch Loop、Check-in、Pattern Detail WIP、Export Studio |
| **Steepo** | **`brew_sessions_v1`（prefs JSON 串）** | **`leafPhotoRelativePath`** → `user_media/photos/mock_leaf_*.png` | Pour Desk 最近条、Steep Atlas 趋势/列表、Export Preview |
| **Pureio** | **`folders_index_v1` + `pairs_index_v1` + `journal_index_v1`（prefs JSON 串）** | **`photoRelativePath`** → `user_media/photos/mock_label_*.png` | Fine Desk streak、Ref Vault 文件夹/配对/日志、Profile 余额 |
| **Treloo** | **`saved_looks_v1`（prefs JSON 串）** | **`photoRelativePath` / `mirrorPhotoRelativePath`** → `user_media/photos/mock_treloo_*.png` | Silk Folio 瀑布流（4 条）、Compare、Saved Look Detail、Fit Summary Export |
| **Petloo** | **`teqpe_pets_v1` + `teqpe_moments_v1` + `teqpe_collage_v1`（prefs JSON 串）** | **`photoRelativePath`** → `user_media/photos/mock_*_*.png` | Milestone Board tally / Recent、Lane 轮播、Collage 4 pin、Year Compare、Keeper Hub 余额 |
| **Braoio** | **`gather_ledger_v1`（prefs JSON 串）** | **`screenshots`** → `user_media/photos/mock_step_*.png` | Gather Ledger 列表（4 条）、Saved Recipe Detail（prepNote + step screenshots）、Compose Week Card、Profile 余额 |
| **Runioy** | **`drill_album_v1`（prefs JSON 串）** | **`formPhotoPath`** → `user_media/photos/demo_*_form.png` | Drill Album 列表（4 条）、Saved Drill Detail、Remix Workshop、Weekly Summary Export、Pace Desk 余额 |
| **Inkloo** | **`practice_sheets_v1` + `habit_logs_v1`（Documents JSON 文件）** | **`photoRelativePath`** → `user_media/photos/demo_*.png` | Script Entry Velocity、Shelf 列表（4 条）、Sheet Detail 附图、Export Summary、Atelier 余额 |
| **Skinoo** | **`skinoo_season_folders_v1` + `skinoo_combos_v1` + `skinoo_followalong_v1` 等 6 vault（prefs JSON 串）** | **`labelPhotoPath`** → `user_media/photos/mock_*.png` | Glowplan 季节 folder + 进度圆环、FollowShelf 列表（4 combo + 3 pin）、Folder Detail AM/PM、Dermal 余额 |
| **Pawioo** | **`paaow_pets_v1` + `paaow_logs_v1`（WebKit localStorage JSON 串）** | **`photoPath` / `comfortPhotoPath`** → `selfies/mock_pawioo_*.png` | Journal 列表（4 条）、Compare、Category chart、Household 2 pet、Export / Store 余额 |

**demo_mock 截图金额惯例**（87-0630 四包统一，非 IAP catalog）：

| pref key | 值 | 用途 |
|----------|-----|------|
| `coin_balance` | **25** | Profile / Coin Store 展示非零余额 |
| `free_remaining_v1` | **2** | 免费档总数 3 时展示「已用 1 次」 |
| `streak_count_v1` | 3–5 | Fine Desk streak 链有数据 |
| `streak_last_date_v1` | `{{TODAY}}` | 避免 streak 冷启动归零 |

**Steepo 标准流程**（87-0630）：

```bash
cd Steepo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>   # 截前可先清
python3 import_demo.py import --udid <UDID>  # 须 flutter. 前缀 manifest
# 完全杀 App 冷启动
```

- manifest：`preferencesKeyPrefix: "flutter."`；`brew_sessions_v1: "{{FILE:json/brew_sessions.json}}"`（7 条、含 Oolong 叶图）
- 已 push：`Steepo-Flutter` **`810bcfb`**（`chore(demo): add Steepo brew sessions mock bundle for screenshots`）
- 勿用错误 hero 占位 PNG 当 Tab 装饰；Tab 用 `RisedIsoHeroGraphic`

**Knitio WIP 标准流程**（勿偏题拷 `assets/`）：

```bash
cd <App>/demo_mock
python3 generate_media.py          # placeholders → media/user_media/photos/
python3 import_demo.py import      # copy + prefs；杀 App 冷启动
```

**Pureio 标准流程**（87-0630）：

```bash
cd Pureio/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# 完全杀 App 冷启动
```

- manifest：`preferencesKeyPrefix: "flutter."`；三 vault key 均 `{{FILE:json/*.json}}`
- 已 push：`Pureio-Flutter` **`82d5ca2`**（`chore(demo): add Pureio vault mock bundle for screenshots`）
- 配对/日志字段对齐 `PwkuPairwkuRecord` / `PwkuJournalwkuRecord` `fromJsonwku`

**Treloo 标准流程**（87-0701）：

```bash
cd Treloo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# 完全杀 App 冷启动
```

- manifest：`preferencesKeyPrefix: "flutter."`；`saved_looks_v1: "{{FILE:json/saved_looks.json}}"`（**4 条**，规范 3–5）
- 首条对齐 ROUTE_DEMO_PLAN「Full Circle Day Skirt / Tea Party」；含 reference + mirror 占位图
- 截图金额：`coin_balance: 25`、`free_remaining_v1: 2`（已导出 1 次）
- 字段对齐 `VnSavedLookAr.vnFromJsonAr`

**Braoio 标准流程**（87-0701）：

```bash
cd Braoio/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# 完全杀 App 冷启动
```

- manifest：`preferencesKeyPrefix: "flutter."`；`gather_ledger_v1: "{{FILE:json/gather_ledger.json}}"`（**4 条**，规范 3–5）
- 首条对齐 ROUTE_DEMO_PLAN「Simple Weeknight Pasta」：prep note + 2 张 step screenshot；其余 3 条供 Filter / Compose 多选
- **一 tutorialId 一条**（与 `persistGatherEntryepy` upsert 语义一致；勿同教程 mock 两条）
- 字段对齐 `GatherEpyEntry.fromJson`（`screenshots` / `prepNote` / `thumbPath` 用 asset 路径）
- 截图金额：`coin_balance: 25`、`free_remaining_v1: 3`（ROUTE_DEMO_PLAN 展示「Free exports remaining: 3」）
- 占位图 3 张（pasta boil/sauce · salad chop），各不同 label/rgb
- 参考实现：`cursor-ios-batch/output/20260630-001-87-0701/Braoio-Flutter/Braoio/demo_mock/`

**Runioy 标准流程**（87-0701）：

```bash
cd Runioy/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# 完全杀 App 冷启动
```

- manifest：`preferencesKeyPrefix: "flutter."`；`drill_album_v1: "{{FILE:json/drill_album.json}}"`（**4 条**，规范 3–5）
- 首条对齐 ROUTE_DEMO_PLAN「Calves & Achilles / Speed goal / form photo」；含 1 条 Remix（2 source + blendWeights）
- 截图金额：`coin_balance: 25`、`free_remaining_v1: 3`（ROUTE 展示「Free recap exports remaining: 3」）
- 字段对齐 `FaponMerkDrillRecord.faponFromJson`（`formPhotoPath` / `isRemix` / `blendWeights`）
- 已 commit：`Runioy-Flutter` **`2fb3177`**
- 索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-demo_mock.md`

**Inkloo 标准流程**（87-0702）：

```bash
cd Inkloo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# 完全杀 App 冷启动
```

- manifest：`preferencesKeyPrefix: "flutter."`；**vault 走 Documents 文件**（`copy` → `practice_sheets_v1.json` / `habit_logs_v1.json`），**非** prefs `{{FILE:}}` 串
- **4 practice sheets** + **4 habit logs**（规范 3–5）；首条 Running Horizontal Sweep + 附图
- prefs：`last_sheet_draft_v1` · `templates_unlocked_v1: [uy_clerical_rubbing_pj]`
- 截图金额：`coin_balance: 25`、`free_remaining_v1: 2`
- 字段对齐 `UyPracticeSheetPj.uyFromJsonPj` / `UyHabitLogPj.uyFromJsonPj`
- **2026-07-02 已验证**：`generate_media` → `clear` → `import`（iPhone 16 Plus 1 · `78E6A252-8692-423B-BFCC-FA9237C779CE`）；plist 5 个 `flutter.*` 键 + Documents 4 sheets + 2 PNG
- 索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-demo_mock.md`

**Documents vault 验收**（勿只查 plist）：

```bash
C=$(xcrun simctl get_app_container <UDID> test.duckegg.ios data)
test -f "$C/Documents/practice_sheets_v1.json" && test -d "$C/Documents/user_media/photos"
plutil -p "$C/Library/Preferences/test.duckegg.ios.plist" | rg 'flutter\.'
```

**Pawioo 标准流程**（h5_shell · 20260707）：

```bash
cd Pawioo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# 完全杀 App 冷启动（须先至少运行过一次以生成 WebKit localStorage DB）
```

- manifest：`storageBackend: "h5_webLocalStorage"`；`webLocalStorage` 写入 `welcome_accepted_v1` / `paaow_pets_v1` / `paaow_logs_v1` / `coin_balance_v1` / `free_remaining_v1`
- **2 pets**（Mochi cat · Kuro dog）· **4 logs**（Compare + Category chart 可用）
- 占位图路径 **`selfies/mock_pawioo_*.png`**（非 `user_media/`；Bridge 存图目录为 `Documents/selfies/`）
- 截图金额：`coin_balance_v1: 25` · `free_remaining_v1: 2`
- import 写 WebKit SQLite `ItemTable`，value 编码 **UTF-16-LE**；bool/int 为 plain string（`"true"` / `"25"`），JSON vault 为 `JSON.stringify` 同形字符串
- 参考实现：Pawioo-Flutter 远程仓库 `demo_mock/` · 会话 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-demo-mock灌数-20260707]]

**Stoioo 标准流程**（h5_shell · 20260708）：

```bash
cd Stoioo/demo_mock
python3 generate_media.py
python3 import_demo.py clear --udid <UDID>
python3 import_demo.py import --udid <UDID>
# 冷启动
```

- manifest：`storageBackend: "h5_webLocalStorage"`；键对齐 `rvszp_entry.htm` `loadKey`/`persistKey`
- **3 adapted** · **4 sessions** · **3 archive** · **3 passcodes** · **4 timing_marks**
- 占位图 **`photos/mock_*.png`**（`referencePath` · Bridge 存图目录 `Documents/photos/`）
- 截图金额：`coin_balance_v1: 120` · `free_remaining_v1: 1` · `split_view_unlocked_v1: true`
- 脚本：包内 `import_demo.py`（Naiioo h5 扩展版 copy）
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-demo-mock灌数-20260708]] · 邻包 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-demo-mock灌数-20260708]]

**h5_shell vs tool_flutter 验收**（勿只查 plist）：

```bash
C=$(xcrun simctl get_app_container <UDID> test.duckegg.ios data)
find "$C/Library/WebKit" -name localstorage.sqlite3 | head -1
test -d "$C/Documents/selfies"
```

## 提交信息

```
chore(demo): 添加/更新 demo_mock 演示数据包

- manifest + JSON vault 对齐 ROUTE_DEMO_PLAN
- 生成 user_media ERROR BUILD 占位 PNG
- import_demo 支持多模拟器 list/--udid
- generate_media / import_demo 脚本
```

## 附加资源

- 校验脚本：[scripts/audit_demo_mock.py](scripts/audit_demo_mock.py)
- 参考 generate_media：[scripts/generate_media.py](scripts/generate_media.py)
- 参考 import_demo：[scripts/import_demo.py](scripts/import_demo.py)
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-demo-mock灌数-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-demo-mock灌数-20260708]]

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
