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

## 本地跑包（Knitio，2026-06-30）

| 项 | 说明 |
|----|------|
| 环境 | Flutter 3.24.5 / Dart 3.5.4；`PUB_HOSTED_URL=https://pub.flutter-io.cn` |
| 现象 | `flutter clean` 后 `flutter run` → `pub get` 崩于 `HostedSource._getAdvisories` |
| 修复 | 清镜像 advisories 缓存 → `flutter pub get` → `flutter run` ✅ |
| 沉淀 | `01_tech_common/Flutter-pub-mirror-advisories-pitfall.md` |

```bash
rm -rf ~/.pub-cache/hosted/pub.flutter-io.cn/.cache/*-advisories.json
flutter pub get
flutter run
```

---

## Knitio UI 修正（2026-06-30，已 push → `34de778` / `bd511d0`）

| 项 | 说明 |
|----|------|
| Tab Shell FAB | 见下节；`bd511d0` |
| 导出/录音弹窗 | `ysBusyDialogLk`、录音 sheet 用 `ysSheetShellLk` |
| Shelf finished 溢出 | 100px bento 格内去掉 `displayLarge`，改标题+日期 |
| Splash 深色固定 | 改 `ysSplashGradientLk` 随 `ThemeMode.system` |
| 沉淀 | **`01_tech_common/Flutter-ui-layout-pitfalls.md`**（FAB / Shelf / Splash 三节） |

### Tab Shell FAB（`bd511d0`）

| 项 | 说明 |
|----|------|
| 现象 | Stitch Loop「+」FAB 悬在中部、距 segment bar 一大段空白 |
| 根因 | FAB 与 bottom nav **跨层级**，非同一 `Scaffold` |
| 修复 | `YsMainShellLk` → `Scaffold(body: PageView, bottomNavigationBar, floatingActionButton)` |

---

## Passoo A 面修复（2026-06-30，已 push → `a1c5b5a`）

> **完整索引**：`03_inbox/Passoo-20260630-A面修复索引.md`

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
| 技能 | `02_audit_risk/a面研发checklist/05-Flutter演示mock/SKILL.md` §shared_preferences 前缀 |


| 项 | 说明 |
|----|------|
| prefs 无效果 | 缺 `flutter.` 前缀、缺 `patterns_v1` → 见 §05 SKILL |
| WIP 无图 | 须 **`placeholders` → `generate_media.py` → `copy`**；**勿**从 `assets/` 拷真图 |
| 截图文案 | 5 patterns + `ROUTE_DEMO_PLAN.md`；日期占位 `{{TODAY}}` / `{{DAYS_AGO:N}}` |
| 标准命令 | `generate_media.py` → `import_demo.py import` → 杀 App 冷启动 |
| 沉淀 | **`02_audit_risk/.../05-Flutter演示mock/SKILL.md`**（Knitio 行 + WIP 流程） |

---

## Knitio B 面合包（2026-06-30，已 push → `55fb094`）

| 项 | 说明 |
|----|------|
| 路径 | `WanFaGuiYi/a_side_packages/Knitio/Knitio/` |
| 分支 | `【LanLin_Web_Swift_P_Stage_16.3】/feature/ios_1.1.0_rename` |
| 13 步 check | #4–6 域名/OneLink 已核对；#9/#10/#11/#13 已修 |
| 完整索引 | **`03_inbox/Knitio-20260630-B面合包索引.md`** |

---

## 关联全局文档

| 主题 | 位置 |
|------|------|
| Knitio B 面合包 | `03_inbox/Knitio-20260630-B面合包索引.md` |
| 批次地图 / Phase / Git / 产A registry | `01_tech_common/cursor-ios-batch项目地图.md` §14 |
| UI 布局踩坑 | `01_tech_common/Flutter-ui-layout-pitfalls.md` |
| demo_mock checklist | `02_audit_risk/a面研发checklist/05-Flutter演示mock/SKILL.md` |
| Passoo A 面全量修复 | `03_inbox/Passoo-20260630-A面修复索引.md` |
| 协议链接 checklist | `02_audit_risk/a面研发checklist/04-Flutter协议链接/SKILL.md` |
| B 面 13 步 checklist | `02_audit_risk/b面合并checklist/SKILL.md` |
| Git 手册 | `cursor-ios-batch/project-commands/Git仓库操作命令.md` |
| 对话沉淀 | `03_inbox/cursor-ios-batch对话沉淀-20260629.md` |
