# Knitio / Passoo / Steepo / Pureio 批次索引（87-0630）

> 产出目录：`A-Crush/cursor-ios-batch/output/20260629-001-87-0630/`  
> 任务台账：`tasks/87-0630/`  
> 远端：Codeup `linlin/{AppName}-Flutter.git`（HTTPS）

---

## 批次快照

| 应用 | 全称 | 状态管理 | 架构 | 首个商品Code | 编程风格 |
|------|------|----------|------|--------------|----------|
| Knitio | Knitio - Soft & Loop | MobX | MVC | Yarn00 | 英国人 |
| Passoo | Passoo - Ready & Visa | GETX | VIPER | Visa00 | 英国人 |
| Steepo | Steepo - Calm & Pour | Bloc | VIPER | Steep00 | 英国人 |
| Pureio | Pureio - Fine & Pair | MobX | VIPER | Pair00 | 中国人 |

---

## Git 提交记录

### 首次导入（2026-06-30）

| 仓库 | Commit | 说明 |
|------|--------|------|
| Knitio-Flutter | `afba78d` | Initial commit: batch Flutter app |
| Passoo-Flutter | `66ef030` | 同上 |
| Steepo-Flutter | `2c96c57` | 同上 |
| Pureio-Flutter | `c22fc89` | 同上 |

操作要点：仓库根 `output/.../{App}-Flutter/`；根目录 `.gitignore` 来自 `assets/忽略文件模版.md` + 忽略 `build/`（Phase 7 日志）；`master` 分支 HTTPS 推送。

### 协议链接（2026-06-30）

| 仓库 | Commit | 说明 |
|------|--------|------|
| Knitio-Flutter | `859b9c2` | fix(legal): 配置隐私协议与用户协议在线链接 |
| Passoo-Flutter | `67d25b0` | 同上 |
| Steepo-Flutter | `11879c8` | 同上 |
| Pureio-Flutter | `028cf36` | 同上 |

### UI 与 demo_mock（2026-06-30，已 push）

| 仓库 | Commit | 说明 |
|------|--------|------|
| Knitio-Flutter | `bd511d0` | feat(ui): Shell 与子页视觉；Tab FAB 改 Shell Scaffold |
| Knitio-Flutter | `5fac6d4` | chore(demo): demo_mock 脚手架 |
| Knitio-Flutter | `34de778` | feat(ui): 导出/录音弹窗、Shelf 溢出、Splash 随系统主题 |
| Knitio-Flutter | `f0f6c18` | feat(demo_mock): 截图文案 + ERROR BUILD 占位 WIP 图 |
| **Passoo-Flutter** | **`a1c5b5a`** | **fix(iap): StoreKit 无超时 + Obx；导出四布局/Compare 导出/demo_mock/Splash + 测试** |
| Pureio-Flutter | `e369d1d` | chore(demo): demo_mock 脚手架（Phase 8 模板） |

### Pureio A 面修复 + demo_mock（2026-06-30，已 push → `32467ab`）

| Commit | 说明 |
|--------|------|
| `79bdb0b` | feat(ui): Tab Shell 自定义底栏、Fine Desk、cheat sheet 预览 + `cheat_wku_basic.png` |
| `183612b` | feat(ui): Ref Vault / Profile / Coin Store |
| `82d5ca2` | chore(demo): vault mock（folders/pairs/journal + 3×标签图 + canonical import_demo） |
| `32467ab` | test: cheat 图标 / abuse form / pairing CTA 滚动可见 |

远端：`Pureio-Flutter.git` `master` 已与本地同步（`e369d1d..32467ab`）。

### Steepo A 面修复 + demo_mock（2026-06-30，已 push → `810bcfb`）

| Commit | 说明 |
|--------|------|
| `2cf5b64` | fix(legal): WKWebView 3.17.0 + 延迟 load |
| `123ea07` | feat(ui): Splash / Welcome 美化 |
| `ef6e0ca` | feat(ui): 空态插图 + 文案 + CTA |
| `5e3fc73` | fix(ui): Tab Hero 紧凑头 + 等距装饰 |
| `d046c58` | feat(ui): Brew / Pack / Store / Premium 流程 |
| `c3dbcaf` | feat(ui): 导出摘要卡印章 layout |
| `643725f` | feat(ui): Session Detail hero + 分组 |
| `de4f41b` | feat(ui): Voice note sheet |
| `7e5297b` | fix(flow): Save 后 await bloc 再 pop |
| `65859c1` | fix(ui): Atlas 统计块 / 趋势条 |
| **`810bcfb`** | **chore(demo): brew_sessions_v1 + 3×叶图 + canonical import_demo** |

远端：`https://codeup.aliyun.com/.../Steepo-Flutter.git` `master` 已与本地同步（`5093b4c..810bcfb`）。

| A-Crush | Commit | 说明 |
|---------|--------|------|
| A-Crush | `46e49aa` | feat(batch): demo_mock import/scaffold（flutter 前缀、日期占位） |
| A-Crush | `8da18ff` | feat(batch): 产A registry + 87-0701~0703 批次 |
| A-Crush | `45764ea` | chore(batch): 维度台账与提示词 |

---

## 协议链接（隐私 → 用户协议）

| 应用 | 隐私协议 | 用户协议 | 托管 |
|------|----------|----------|------|
| Knitio | `https://docs.google.com/document/d/13pH0wkEI7g_Ess3bXJo9EWDdArSFeKvYk4ATO5EzfP0/view` | `https://docs.google.com/document/d/1HMBZh1TVIgvN0jOebmmCpaMFj4aZshRkh6IIGTbWZEc/view` | Google Docs |
| Passoo | `https://docs.qq.com/doc/DQ1N1eFB6YnNMcWdO` | `https://docs.qq.com/doc/DQ2R1TGpqcGtHU1px` | 腾讯文档 |
| Steepo | `https://1drv.ms/w/c/7d8ba11f366a0477/IQC0J8y3NQqESpB_LAQgVKtbAbsRK_u6SnVasdJAZ6sy_HM` | `https://1drv.ms/w/c/7d8ba11f366a0477/IQDl6GC8bZplQpbKuuJn0zb0AW6APW2IEHy0NO5JHQzV0PU` | OneDrive 短链 |
| Pureio | `https://www.kdocs.cn/l/crBW81ILTFZu` | `https://www.kdocs.cn/l/cb4JRNGG5O50` | 金山文档 |

### 代码常量路径（欢迎页 + Profile 共用）

| 应用 | 文件 | 字段 |
|------|------|------|
| Knitio | `lib/ysklk_knitio/ysklk_skin/ys_legal_urls_lk.dart` | `ysPrivacyUrlLk` / `ysTermsUrlLk` |
| Passoo | `lib/wnpau_passoo/wnpau_skin/wnpau_wn_legal_urls.dart` | `privacywnUrl` / `termswnUrl` |
| Steepo | `lib/rised_steepo/rised_helper/rised_asset_paths.dart` | `RisedLegalUrls.risedPrivacyUrl` / `risedTermsUrl` |
| Pureio | `lib/pwku_pureio/pwku_spark_gate/pwku_mod_entities/pwku_app_wku_config.dart` | `privacywkuUrl` / `termswkuUrl` |

产品文档 `{应用全称}.md` 同级两行 `Privacy Agreement` / `User Agreement` 已回填；`产品文档规范.md` 仍为模板占位，勿改。

---

## 流水线状态（对话时）

| 项 | 说明 |
|----|------|
| Phase 6 | 四包 ✅（a_side audit 语义等价已修，见项目地图 §8） |
| Phase 7 | 四包 `flutter test` 全绿；gate 误杀已修（项目地图 §9） |
| Phase 9 | 配图 Agent 步；本索引未记录 Phase 9 完成态 |
| Git | 脚本不自动 init/push；见 `project-commands/Git仓库操作命令.md` |

---

## 本地跑包

### Knitio（2026-06-30）— pub get 阶段 advisories 崩

| 项 | 说明 |
|----|------|
| 环境 | Flutter 3.24.5 / Dart 3.5.4；`PUB_HOSTED_URL=https://pub.flutter-io.cn` |
| 现象 | `flutter clean` 后 `flutter run` → `pub get` 崩于 `HostedSource._getAdvisories` |
| 修复 | 清镜像 advisories 缓存 → `flutter pub get` → `flutter run` ✅ |
| 沉淀 | `2_领域/iOS-Flutter-开发/Flutter-pub-mirror-advisories-pitfall.md` §A |

```bash
rm -rf ~/.pub-cache/hosted/pub.flutter-io.cn/.cache/*-advisories.json
flutter pub get
flutter run
```

### Steepo（2026-06-30）— Xcode 编译期 pub-cache 缺包

| 项 | 说明 |
|----|------|
| 路径 | `Steepo-Flutter/Steepo/`（含 `pubspec.yaml` 的工程根） |
| 现象 | `pod install` 成功；Xcode build 报 `equatable-2.0.8/lib/equatable.dart` No such file |
| 根因 | `pubspec.lock` 已锁 2.0.8，本地 `~/.pub-cache` 未下载该包 |
| 修复 | 工程根 `flutter pub get` → `flutter build ios --simulator --no-codesign` ✅ |
| 沉淀 | `2_领域/iOS-Flutter-开发/Flutter-pub-mirror-advisories-pitfall.md` §B |

```bash
cd Steepo
flutter pub get
flutter run
```

### Steepo Splash 美化（2026-06-30）

| 项 | 说明 |
|----|------|
| 文件 | `lib/rised_steepo/rised_prism_flow/rised_splash_layer.dart` |
| 问题 | hero 方图硬边、chip 左上角、上下留白、标题叠图；**浅色系统仍显示深蓝 Splash** |
| 修复 | 居中 Column + 圆角 hero 卡片 + grain/光晕 + 渐变字标；**浅色用 surface→primaryContainer 渐变 + onSurface 字标** |
| 沉淀 | `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Boot Splash hero |

### Steepo 协议 WebView 闪退（2026-06-30）

| 项 | 说明 |
|----|------|
| 现象 | Welcome 点 Terms/Privacy → `didReceiveAuthenticationChallenge` pigeon Fatal error，Lost connection |
| 根因 | ① `webview_flutter_wkwebview` 3.18+ 认证挑战 pigeon 回归；② `loadRequest` 在 WebView 入树前触发 |
| 修复 | `dependency_overrides: webview_flutter_wkwebview: 3.17.0`；`await setOnHttpAuthRequest`；**勿调 setOnSSlAuthError（3.17 未实现）**；`addPostFrameCallback` 再 load |
| 文件 | `rised_legal_web_layer.dart` |
| 沉淀 | `2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls.md`；`cursor-ios-batch/docs/Flutter常见陷阱.md` §6 |

### Steepo Welcome 内容补充（2026-06-30）

| 项 | 说明 |
|----|------|
| 文件 | `rised_welcome_layer.dart` |
| 约束 | 视觉蓝图禁止 iso hero；合规 Checkbox + Continue 底部固定 |
| 补充 | grain 背景 + intro 卡片 + 3 功能行（预设包 / 冲泡记录 / 对比导出） |

### Steepo 空态（2026-06-30）

| 项 | 说明 |
|----|------|
| 范围 | Pour Desk / Steep Atlas 无数据态 |
| 改动 | `RisedEmptyShelfTile` 插图 + 文案 + CTA |
| 沉淀 | `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` |

### Steepo Tab Hero + 全页 UI 美化 + 导出/保存流（2026-06-30）

| 项 | 说明 |
|----|------|
| Tab Hero | 程序化等距装饰 + 紧凑 header + SafeArea（去沉浸状态栏、去角浮图） |
| 内页美化 | Gem Store / Brew Sheet / Preset Packs / Filter / Quiet Shelf / Premium / Pour Desk / Atlas / Session Detail / Compare / Export Preview / Voice sheet |
| 导出卡 | **`RisedExportSummaryCard`** + RepaintBoundary WYSIWYG + 叶照预加载（见 `Flutter-widget-rasterize-export.md`） |
| 保存流 | Brew Sheet Save → **await SessionBloc upsert** → snack → **pop**；Apply 来自 pack 时 pop 回 Preset Packs |
| Premium 调试 | **`kDebugMode`** 按钮 + `RisedWalletBloc.risedDebugUnlockPremium()`（上架前删） |
| 溢出修复 | Atlas 柱图 clamp、Gem Promo `FittedBox`、Compare metric 改 Column、Quiet Shelf 余额 Row 勿乱加 suffix |
| 测试 | `export_preview_test` / `score_compare_detail_test` / `voice_note_panel_test` / `main_tool_flow_test`（Save pop 后 Recent brews → Edit → Export） |
| 沉淀 | `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §趋势图柱 / Compare 窄宽 / 表单 pop / Tab 美化表 |

**主要文件**

| 模块 | 路径 |
|------|------|
| 导出 | `rised_export_preview_layer.dart` |
| 保存 pop | `rised_brew_sheet_layer.dart` |
| Compare | `rised_session_detail_layer.dart` → `RisedScoreCompareLayer` |
| Voice | `rised_voice_note_layer.dart` |
| Pour / Atlas | `rised_pour_desk_layer.dart` / `rised_steep_atlas_layer.dart` |

### Steepo demo_mock（2026-06-30，已 push → `810bcfb`）

| 项 | 说明 |
|----|------|
| vault | **`brew_sessions_v1`** ← `json/brew_sessions.json`（7 sessions，Oolong/White 带叶图） |
| prefs | `welcomeAccepted`、`free_remaining_v1: 2`、`coin_balance: 25`；**`preferencesKeyPrefix: "flutter."`** |
| 媒体 | `mock_leaf_oolong.png` / `mock_leaf_white.png` / `mock_leaf_green.png`（ERROR BUILD 水印） |
| 脚本 | canonical `import_demo.py`（`{{FILE:}}`、`{{DAYS_AGO:N}}`、多模拟器 `--udid`） |
| 标准命令 | `generate_media.py` → **`import_demo.py clear --udid <UDID>`** → **`import_demo.py import --udid <UDID>`** → **杀 App 冷启动** |
| 验证 | `plutil -p …/test.duckegg.ios.plist \| rg flutter.brew_sessions_v1` |
| audit | `python3 demo_mock/audit_demo_mock.py .` → OK |
| 已测 UDID | `78E6A252-8692-423B-BFCC-FA9237C779CE`（iPhone 16 Plus 1） |
| 沉淀 | `05-Flutter演示mock/SKILL.md` Steepo 行 |

### Steepo 内购商品配置（2026-06-30，Dart 硬编码）

| 项 | 说明 |
|----|------|
| **诉求** | 沙盒联调时**随手改 productId**，不要 JSON 读取、不要 `Steep`+index 自动生成 |
| **演进** | `risedProductIdFor(index)` → JSON 每行 `productId` → **最终 Dart const catalog** |
| **真源（运行时）** | `lib/rised_steepo/rised_helper/rised_iap_catalog.dart` — 20 档 `RisedIapProductEntity`，`risedProductId` 字面量 |
| **加载** | `rised_gem_store_presenter.dart` → `_risedLoadLocalCatalog()` 同步 `List.from(RisedIapCatalog.*)`；StoreKit query 用 catalog 内全部 ID |
| **不再使用** | `assets/iap-products.json`（已从 `pubspec.yaml` 移除）；`RisedAssetPaths.risedIapJson` 已删 |
| **仍保留（非 runtime）** | 根 `iap-products.json`、`iap-catalog.generated.md` — batch / ASC 对照 |
| **改 ID 测商品** | 改 catalog 对应 `risedProductId` → ASC / StoreKit 同 ID → 热重启 |
| **内购页 UI** | Gem Store 双专区（Regular + Limited Promo）；Bloc + VIPER Presenter；本地 catalog 兜底价 + StoreKit overlay |
| **关联踩坑** | query 失败仍展示列表、禁 `.timeout()`、cancel 静默 — 见 `Flutter-iap-storekit-pitfalls.md` |
| **测试** | `test/a_side/iap_loader_test.dart`、`test/pages/gem_store_test.dart` |

**主要文件**

| 模块 | 路径 |
|------|------|
| Catalog | `rised_iap_catalog.dart` |
| Presenter | `rised_gem_store_presenter.dart` |
| UI | `rised_gem_store_layer.dart` |

---

## Knitio UI 修正（2026-06-30，已 push → `34de778` / `bd511d0`）

| 项 | 说明 |
|----|------|
| Tab Shell FAB | 见下节；`bd511d0` |
| 导出/录音弹窗 | `ysBusyDialogLk`、录音 sheet 用 `ysSheetShellLk` |
| Shelf finished 溢出 | 100px bento 格内去掉 `displayLarge`，改标题+日期 |
| Splash 深色固定 | 改 `ysSplashGradientLk` 随 `ThemeMode.system` |
| 沉淀 | **`2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md`**（FAB / Shelf / Splash 三节） |

### Tab Shell FAB（`bd511d0`）

| 项 | 说明 |
|----|------|
| 现象 | Stitch Loop「+」FAB 悬在中部、距 segment bar 一大段空白 |
| 根因 | FAB 与 bottom nav **跨层级**，非同一 `Scaffold` |
| 修复 | `YsMainShellLk` → `Scaffold(body: PageView, bottomNavigationBar, floatingActionButton)` |

---

## Passoo A 面修复（2026-06-30，已 push → `a1c5b5a`）

> **完整索引**：`1_项目/A-Crush/cursor-ios-batch/合包索引/Passoo-20260630-A面修复索引.md`

| 类别 | 要点 |
|------|------|
| Export Studio | 四 layout **结构差异化**；Embassy 仅顶 decor band，防 overflow |
| Compare | 选案 sheet 对比度；Share → **Export to Photos**（RepaintBoundary + Gal） |
| Splash | 品牌区 `Center` + `textAlign` |
| demo_mock | `flutter.` prefs 前缀 + canonical `import_demo.py`（见下节） |
| IAP | 删 `.timeout()`；Coin Store **`Obx`** 绑 `purchaseInProgress`；沙盒可暂用 `311400` 测 SKU |
| 测试 | 全量 **42/42**；export 4×3 尺寸 |

---

## Passoo demo_mock（2026-06-30）

| 项 | 说明 |
|---|---|
| 根因 | iOS `shared_preferences` 实际 key 为 **`flutter.<logicalKey>`**；无前缀 import 会「成功但 App 空态」 |
| 修复 | `manifest.json` 加 `"preferencesKeyPrefix": "flutter."`；`import_demo.py` 用全局大脑 canonical 版 |
| visa cases | `sharedPreferences.visa_cases_v1`: `"{{FILE:json/visa_cases.json}}"` |
| 验证 | `plutil -p .../test.duckegg.ios.plist` 应见 `flutter.visa_cases_v1` |
| 技能 | `2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md` §shared_preferences 前缀 |


| 项 | 说明 |
|----|------|
| prefs 无效果 | 缺 `flutter.` 前缀、缺 `patterns_v1` → 见 §05 SKILL |
| WIP 无图 | 须 **`placeholders` → `generate_media.py` → `copy`**；**勿**从 `assets/` 拷真图 |
| 截图文案 | 5 patterns + `ROUTE_DEMO_PLAN.md`；日期占位 `{{TODAY}}` / `{{DAYS_AGO:N}}` |
| 标准命令 | `generate_media.py` → `import_demo.py import` → 杀 App 冷启动 |
| 沉淀 | **`2_领域/App-Store-审核风控/.../05-Flutter演示mock/SKILL.md`**（Knitio 行 + WIP 流程） |

---

## Pureio A 面修复（2026-06-30，已 push → `32467ab`）

| 类别 | 要点 |
|------|------|
| Tab Shell | 自定义 `_PwkuTabwkuNavBar`（圆角选中态 + outline/rounded 双图标）；`PwkuSectionwkuHeader` 透明底 |
| Fine Desk | 配对 desk / streak / journal attach / cheat 入口改 `Icons.article_outlined` |
| Ref Vault | 文件夹 / concern 浏览 / journal timeline / detail 全量 UI 美化 |
| Profile + Coin Store | 余额 hero、免费次数、IAP 双专区列表 |
| Cheat 预览 | `PwkuCheatwkuPreviewLayer` + 基础模板 PNG 更新 |
| 测试 | `main_tool_flow_test` ensureVisible + 新 cheat 图标；abuse form 字符计数 |

**主要文件**

| 模块 | 路径 |
|------|------|
| Tab Shell | `pwku_shell_wku_view.dart` |
| Fine Desk | `pwku_fine_wku_views.dart` |
| Ref Vault | `pwku_vault_wku_views.dart` |
| Profile / Store | `pwku_profile_wku_views.dart` / `pwku_coin_wku_store_view.dart` |
| Cheat | `pwku_cheat_wku_views.dart` |
| IAP catalog | `pwku_iap_wku_catalog.dart`（Pair00–19，Dart const，与 `iap-products.json` 一致） |

### Pureio demo_mock（2026-06-30，已 push → `82d5ca2`）

| 项 | 说明 |
|----|------|
| vault | **`folders_index_v1` / `pairs_index_v1` / `journal_index_v1`** ← `json/*.json`（2 文件夹、3 配对、3 日志） |
| prefs | `welcomeAccepted`、`free_remaining_v1: 2`、`coin_balance: 25`、`streak_count_v1: 5`；**`preferencesKeyPrefix: "flutter."`** |
| 金额惯例 | 与 Steepo/Passoo 批次标准一致：`coin_balance: 25`；`free_remaining_v1: 2`（免费档 3 次中已用 1 次，Profile 可展示剩余） |
| 媒体 | `mock_label_serum.png` / `mock_label_brow.png` / `mock_label_lip.png`（ERROR BUILD 水印）→ journal `photoRelativePath` |
| 脚本 | canonical `import_demo.py`（`{{FILE:}}`、`{{DAYS_AGO:N}}`、多模拟器 `--udid`） |
| 标准命令 | `generate_media.py` → **`import_demo.py clear --udid <UDID>`** → **`import_demo.py import --udid <UDID>`** → **杀 App 冷启动** |
| 验证 | `plutil -p …/test.duckegg.ios.plist \| rg flutter.(coin_balance\|free_remaining\|pairs_index)` |
| audit | `python3 demo_mock/audit_demo_mock.py .` → OK |
| 已测 UDID | `78E6A252-8692-423B-BFCC-FA9237C779CE`（iPhone 16 Plus 1，与 Steepo 同机） |
| 沉淀 | `05-Flutter演示mock/SKILL.md` Pureio 行 |

---

## Knitio B 面合包（2026-06-30，已 push → `55fb094`）

| 项 | 说明 |
|----|------|
| 路径 | `WanFaGuiYi/a_side_packages/Knitio/Knitio/` |
| 分支 | `【LanLin_Web_Swift_P_Stage_16.3】/feature/ios_1.1.0_rename` |
| 13 步 check | #4–6 域名/OneLink 已核对；#9/#10/#11/#13 已修 |
| 完整索引 | **`1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-20260630-B面合包索引.md`** |

---

## Pureio B 面合包（2026-06-30，本地 → `aba1f68`）

| 项 | 说明 |
|----|------|
| 路径 | `WanFaGuiYi/a_side_packages/Pureio/Pureio/` |
| 分支 | `【LanLin_Web_Eva_Swift_A_Stage_1.1】/feature/ios_1.1.0_rename` |
| 13 步 check | #9/#10/#12/#13 已修；#4–6 待业务核对 `powerrise.beer` / `pureiowls.onelink.me` |
| 完整索引 | **`1_项目/A-Crush/cursor-ios-batch/合包索引/Pureio-20260630-B面合包索引.md`** |

---

## 关联全局文档

| 主题 | 位置 |
|------|------|
| Knitio B 面合包 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-20260630-B面合包索引.md` |
| Pureio B 面合包 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Pureio-20260630-B面合包索引.md` |
| 批次地图 / Phase / Git / 产A registry | `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` §14 |
| UI 布局踩坑 | `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` |
| demo_mock checklist | `2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md` |
| Passoo A 面全量修复 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Passoo-20260630-A面修复索引.md` |
| IAP 踩坑（loading / cancel / 硬编码 catalog） | `2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls.md` |
| IAP 档位维护 / §7 沙盒硬编码 | `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch内购档位维护.md` |
| 协议链接 checklist | `2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL.md` |
| B 面 13 步 checklist | `2_领域/App-Store-审核风控/b面合并checklist/SKILL.md` |
| Git 手册 | `cursor-ios-batch/project-commands/Git仓库操作命令.md` |
| 对话沉淀 | `1_项目/A-Crush/cursor-ios-batch/合包索引/cursor-ios-batch对话沉淀-20260629.md` |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
