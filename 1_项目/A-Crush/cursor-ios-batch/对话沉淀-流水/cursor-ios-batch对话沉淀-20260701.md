# cursor-ios-batch 对话沉淀（2026-07-01）

> 来源：87-0701 批次（Treloo / Petloo / Runioy / Braoio）A 面收尾、Git 首次 push、assets 对齐  
> 已提炼至 `2_领域/`、`2_领域/App-Store-审核风控/`、`1_项目/A-Crush/cursor-ios-batch/合包索引/*-20260701-A面索引.md`

---

## 批次快照 87-0701

| 应用 | 主题 | 远端 HEAD（2026-07-01） | 索引 |
|------|------|-------------------------|------|
| Treloo | Vintage fit lookup | `5c25439` | `Treloo-20260630-A面修复索引.md` |
| **Petloo** | Multi-pet milestone archive | **`26cc7bd`** | **`Petloo-20260701-A面索引.md`** |
| Runioy | Running muscle-group drills | `9ee7897` | `Runioy-20260701-A面索引.md` |
| Braoio | Cooking duration buckets | `b3bb27a` | `Braoio-20260701-A面索引.md` |

产出目录：`output/20260630-001-87-0701/`。

---

## Petloo 关键结论（assets）

1. **phase9 True ≠ assets 合格**：manifest live 为 Phase3 layout slot（tab_scene），代码用 `TeqpeAssetPathsqe` 别名 → 10 张 runtime PNG 同 MD5 uniform 占位仍可通过 gate。
2. **对齐动作**：删 5 UNUSED slot PNG → manifest 改 8 条 live → Agent GenerateImage → `install_generated.py --force` → `audit_assets` exit 0。
3. **Git**：独立仓 `Petloo-Flutter/`；`fix(assets)` → `26cc7bd` 已 push；协议/WebView/YearCompare 修复在本地工作区待 push。

4. **UI 精修（同批次对话）**：Tally 弹窗空态 · Tab `TeqpeTabRailqe` · Recap 导出卡叠层+FittedBox 预览 · Collage 全格 pinboard · Add Pin 动态高 sheet · **Year Compare YEAR IN REVIEW 双列卡（固定高/99+/6 图）** — 见 `Petloo-20260701-A面索引.md` §UI 美化与空态补全 · §Year Compare 年度对比卡美化。

5. **全屏背景 + Premium 空态（同批次对话）**：Welcome / `TeqpeShellStackqe` 统一 `splashFrost`+scrim；Manage pets / Lane 筛选空态补 premium 插画；Welcome 重构**勿删** `teqpe_dialog_gateqe` import；debug 解锁按钮已移除 — 见索引 §全屏半透明背景 + Premium 空态补全。

6. **Recap 槽位 + WalletGate 编译（同批次对话）**：Yearly Recap **最多 2 图**、0 图不占 mosaic 槽；`TeqpeWalletGateqe` 补 `foundation.dart` 修复 `ChangeNotifierProvider` iOS 编译 — 见索引 §Yearly Recap mosaic 槽位过多 · §WalletGate 缺 ChangeNotifier import。

7. **demo_mock 无效果（同批次对话）**：import 成功但 App 空态 → App 前台 / `flutter run` 附着时内存 prefs 回写冲掉 `teqpe_*` vault；canonical `import_demo.py` 加 **`terminate_app` + `flush_prefs_daemon`** + JSON 紧凑化；须 **Simulator 图标冷启动** — 见 `05-Flutter演示mock/SKILL.md` §Petloo · `Petloo-20260701-A面索引.md` §demo_mock。

8. **B 面合包 check（2026-07-01）**：合包仓 `WanFaGuiYi/a_side_packages/Petloo/`；Step 8 后 13 步预检；#1 Bonjour/LocalNetwork + #5 PrivacyInfo 丢 A 面 API + #10 ATT 切 root 同 Treloo 模式 → `d3cbdf1`/`f21c562`/`ecccbd8`；域名 `sandrise.today`、OneLink `petloojyn.onelink.me` 已人工核对 — 见 `1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-B面合包索引.md`。

---

## 跨包共性（87-0701）

| 主题 | 沉淀位置 |
|------|----------|
| Assets manifest ≠ lib 路径 | `Flutter-asset-alignment-pitfalls.md` §Petloo · §**Braoio**；checklist #03 SKILL 常见模式 |
| Phase10 程序化 render 双层占位 | `Flutter-asset-alignment-pitfalls.md` §Braoio · §Phase10 程序化 render ≠ Agent 真图 |
| Legal WebView pigeon 闪退 | `Flutter-legal-webview-pitfalls.md`（wkwebview **3.17.0** override） |
| Dropdown value 不在 items | `Flutter-ui-layout-pitfalls.md` §DropdownButton |
| PageView 固定高 + AspectRatio 溢出 | `Flutter-ui-layout-pitfalls.md` §PageView 轮播卡（Petloo Lane Scroll） |
| SingleChildScrollView 空态水平贴左 | `Flutter-ui-layout-pitfalls.md` §SingleChildScrollView 内空态 |
| Petloo ice-blue 二级页美化范式 | `Flutter-ui-layout-pitfalls.md` §Petloo A 面 ice-blue 二级页美化 |
| Petloo Tab Rail / Recap / Collage / Add Pin | `Flutter-ui-layout-pitfalls.md` §Petloo Tab Shell · §Yearly Recap · §Collage Pinboard · §Add Pin 动态高 |
| Yearly Recap mosaic 最多 2 槽 / 无图不占位 | `Flutter-ui-layout-pitfalls.md` §Yearly Recap mosaic 槽位数量 |
| Provider Store 缺 foundation import | `Flutter-ui-layout-pitfalls.md` §Provider Store 缺 foundation |
| IntrinsicHeight + GridView 红屏 | `Flutter-ui-layout-pitfalls.md` §IntrinsicHeight+GridView（Year Compare 预览） |
| Year Compare 固定高导出卡 | `Flutter-ui-layout-pitfalls.md` §Year Compare 固定高；`Flutter-widget-rasterize-export.md` §Petloo Year Compare |
| Petloo 全屏 frost Shell 背景 | `Flutter-ui-layout-pitfalls.md` §Petloo 全屏半透明 Shell 背景 |
| Premium 空态插画覆盖清单 | `Flutter-ui-layout-pitfalls.md` §Premium 空态插画覆盖清单 |
| 重构误删 Legal WebView import | `Flutter-ui-layout-pitfalls.md` §重构 import 误删 Legal WebView |
| demo_mock import 无效果（cfprefsd / 前台回写） | `2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md` §shared_preferences · §Petloo / **§Braoio** 标准流程 |
| Braoio demo_mock gather_ledger 4 条 + step screenshots | `05-Flutter演示mock/SKILL.md` §Braoio · `Braoio-20260701-A面索引.md` §demo_mock |
| Report concern 假请求（Dialog vs 内联按钮） | `Flutter-ui-layout-pitfalls.md` §Report concern 假请求 UX · `Flutter-widget-test-pitfalls.md` §Report 假请求 widget test |
| Gather factory `const []` → Attach failed | `Flutter-dart-model-pitfalls.md` §factory const []；`Braoio-20260701-A面索引.md` §Attach Step Shot Attach failed |
| Gather 书签 Save 重复条目 / upsert by tutorialId | `Flutter-dart-model-pitfalls.md` §Gather Ledger upsert · `test/flows/gather_upsert_test.dart` · `Braoio-20260701-A面索引.md` §Gather upsert |
| Braoio Saved Recipe Detail 用户内容优先布局 | `Flutter-ui-layout-pitfalls.md` §Braoio Saved Recipe Detail · `Braoio-20260701-A面索引.md` §Saved Recipe Detail |
| MobX Observer + TabController 切换无效 | `Flutter-ui-layout-pitfalls.md` §MobX Observer + TabController · `Flutter-widget-test-pitfalls.md` §Tab 切换 widget test |
| MobX Observer 空包（Splash 等静态页） | `Flutter-widget-test-pitfalls.md` §MobX Observer 空包 |
| Braoio Gather Filter 筛选页 polish | `Flutter-ui-layout-pitfalls.md` §Braoio Gather Filter 筛选页精修 |
| Braoio moss+cream 一级 Tab 页美化 | `Flutter-ui-layout-pitfalls.md` §Braoio moss+cream 一级 Tab 页美化范式 |
| Braoio 协议 docs.qq 回填 | `04-Flutter协议链接/SKILL.md` Braoio 行 · `Braoio-20260701-A面索引.md` §协议链接 |
| 多 layout 导出卡：装饰归图 / 结构归代码 | `Flutter-widget-rasterize-export.md` §导出模板 PNG 分工 · §预览 & 选择器共用同一 widget |
| GenerateImage 不出竖版 → 竖版卡全代码画 | `Flutter-widget-rasterize-export.md` §GenerateImage 无法出竖版 |
| Slot 精算 SizedBox+FittedBox 铁律（不截断+无 overflow） | `Flutter-widget-rasterize-export.md` §槽位精算 |
| Braoio FAB.extended 对比度 / GradientFabEpyButton | `Flutter-ui-layout-pitfalls.md` §Braoio FAB.extended |
| Braoio Compose/Premium 二级页 polish | `Flutter-ui-layout-pitfalls.md` §Braoio Meal Prep 选菜/Premium Layout |
| Braoio Moss 确认弹窗（coin gate） | `Flutter-ui-layout-pitfalls.md` §Braoio Moss 风格确认弹窗 |
| OC B 面 ATT 先于 changeRoot（Petloo 87-0701） | `iOS-KoAst-Swift-pitfalls.md` §4 · `Petloo-20260701-B面合包索引.md` |
| Git 分功能 commit | Treloo 12 / Petloo 16+1 / Runioy 15 / Braoio 13 |

---

## Petloo UI 精修（2026-07-01 · 对话批次 · 本地未 push）

7 页统一 **ice-blue 卡片 polish**：分区竖条标题、surfaceContainerHighest 表单卡、AppBar 36 方钮、宠物 accent 色条/头像、Coin Store 渐变 IAP、Lane 轮播 scrim + 页码点。空态根因：`TeqpeEmptyZenqe` 在 ScrollView 内未 `minWidth` 撑满。详见 `Petloo-20260701-A面索引.md` §A 面 UI 精修。

---

## Braoio 关键结论（assets · 2026-07-01）

1. **phase9 True + MD5 无重复 ≠ assets 合格**：manifest 4 条 slot 仍为条纹 PLACEHOLDER；Phase10 程序化 18 张 runtime 图 MD5 各异但仍是渐变框线占位；**`root_epy_grain_layer_ch` 在 Shell 全局 6% opacity 可见**。
2. **对齐动作**：删 4 UNUSED（tab_scene×3 + `grain_epy_shell_film`）→ 从 `本包视觉锁.assetBrief` + `AppEpyConstants` + tutorial JSON 重写 manifest 22 条 → Agent GenerateImage ×22 → `install_generated.py --force` → 完整引用集 22/22。
3. **与 Petloo 差异**：Petloo uniform 同 MD5；Braoio 双层占位（slot 条纹 + Phase10 程序化）+ grain 路径别名 + tutorial JSON seed。
4. **沉淀**：`Flutter-asset-alignment-pitfalls.md` §Braoio · checklist #03 SKILL Braoio 行 · `Braoio-20260701-A面索引.md` §Assets。

---

## Braoio Gather Filter + Splash Observer（2026-07-01 · 对话批次 · 本地未 push）

| 项 | 说明 |
|----|------|
| **Filter 美化** | `GatherFilterEpySheet`：自定义 chip（primary/onPrimary）、分区卡、Report 风固定底栏；去 `Spacer` 空白 |
| **MobX 警告** | Splash 去掉无 observable 的 `Observer` → 消除 `No observables detected…` |
| **验证** | `cuisine_difficulty_filter_panel_test.dart` · `splash_screen_test.dart` pass |
| **沉淀** | `Flutter-ui-layout-pitfalls.md` §Braoio Gather Filter · `Flutter-widget-test-pitfalls.md` §MobX Observer 空包 |
| **索引** | `Braoio-20260701-A面索引.md` §Gather Filter · §Splash Observer |

---

## Braoio Report concern（2026-07-01 · 对话批次 · 本地未 push）

| 项 | 说明 |
|----|------|
| **改动** | `/report` 去 mailto；`AbuseEpyReportHandler` 模拟 1.2s；按钮内联 Sending… → Report Sent → pop Profile |
| **UI** | Welcome 风底栏 + 盾牌说明卡 + 胶囊 Send 按钮（moss/cream 主题） |
| **测试** | `report_concern_form_test.dart` 新增提交流程用例（`tabIndex=2` + `pump(Duration)`） |
| **索引** | `Braoio-20260701-A面索引.md` §Report concern 假请求 + UI 精修 |

---

## Braoio 协议 + Tab + 一级页美化（2026-07-01 · 对话批次 · 本地未 push）

| 项 | 说明 |
|----|------|
| **协议** | Google Sites → **docs.qq** 两条；`bepy_legal_epy_urls.dart` + `Braoio - Simmer & Gather.md` + legal test 断言 |
| **Tab 切换** | `Observer` 须读 `tabIndexepy`；`TabBar.onTap` + `animateTo`；`main_tab_shell_test` 新增切换用例 |
| **UI** | Welcome（Shell+品牌卡+协议卡）· Profile（Kitchen Wallet+分组菜单）· Simmer Atlas（Prompt band+搜索卡+icon chip+列表卡） |
| **共享** | `GradientEpyButton` 禁用态对比度修复 |
| **索引** | `Braoio-20260701-A面索引.md` §协议链接 · §Tab 切换 · §Welcome/Profile/Atlas 美化 |

---

## Braoio demo_mock 演示数据包（2026-07-01 · 对话批次 · 本地未 push）

| 项 | 说明 |
|----|------|
| **原状** | 脚手架空 manifest；`audit_demo_mock.py` 缺 `json/*.json` / PNG |
| **补齐** | `gather_ledger_v1` 4 条 · 3 张 step screenshot 占位 · canonical import 脚本 |
| **对齐 upsert** | mock 每 bundled tutorial **仅 1 条**（pasta_quick / eggs_quick / salad_medium / rice_medium） |
| **金额** | `coin_balance: 25` · `free_remaining_v1: 3` · skip Welcome |
| **验证** | audit exit 0 · clear + import 至 `78E6A252-8692-423B-BFCC-FA9237C779CE` · plist 键正确 |
| **索引** | `Braoio-20260701-A面索引.md` §demo_mock · checklist #05 SKILL §Braoio 标准流程 |

---

## Braoio Gather upsert + Saved Detail 布局（2026-07-01 · 对话批次 · 本地未 push）

| 项 | 说明 |
|----|------|
| **重复记录** | 书签 Save 与子页双轨 → `persistGatherEntryepy` + boot dedupe；bundled 教程 **一 tutorialId 一条** |
| **用户内容去哪了** | 教程详情只录入；**Gather Ledger 详情** 才展示 prepNote / screenshots / voiceNotes |
| **详情布局** | 用户笔记/图/音在前；Step Diagrams 末尾横向小缩略；用户图全宽中大 cover |
| **验证** | `gather_upsert_test.dart` · `saved_recipe_detail_test.dart` pass |
| **沉淀** | `Flutter-dart-model-pitfalls.md` §Gather Ledger upsert · `Flutter-ui-layout-pitfalls.md` §Saved Recipe Detail |
| **索引** | `Braoio-20260701-A面索引.md` §Gather upsert · §Saved Recipe Detail |

---

## Braoio Meal Prep Export Preview 全代码化（2026-07-01 · 对话批次 · 本地未 push）

| 项 | 说明 |
|----|------|
| **原状** | 4 张 `card_epy_*.png` 烘焙线框 + 标题 + 装饰；动态 recipe 内容与烘焙线框永远追不齐；多个付费 layout 都有同样问题 |
| **尝试** | GenerateImage 生成纯装饰竖版背景 → 工具**固定横 3:2**，无法出 3:4；`BoxFit.cover` 到竖版会裁掉两侧装饰 |
| **决策** | 弃背景 PNG 依赖，全部 Flutter 动态渲染 |
| **共享 widget** | `MealLayoutPreviewEpy(compactepy)`：预览页 + Compose layout strip + Premium picker 网格 tile **共用同一 widget**；picker 传空 entries 展示骨架，看到即所得 |
| **4 layout 结构** | classicGrid 2-3-2 grid / magazineStrip 7 横条 / pantryMosaic 7 bento Positioned / sundayTimeline CustomPainter 竖线+7 横条 |
| **槽位精算** | `LayoutBuilder → availW/H → SizedBox(thumbH固定比例) → SizedBox(textH剩余) → FittedBox(scaleDown)+ConstrainedBox(maxWidth)+Text(softWrap无maxLines)`；全文案渲染 + 长内容等比缩小 + 无 overflow |
| **反模式** | `Expanded(Image)` 挤没标题；`Text(maxLines/ellipsis)` 丢字；picker 与 preview 各写一套 |
| **验证** | `meal_prep_export_preview_test` · `weekly_meal_prep_card_composer_test` · `premium_layout_picker_test` pass |
| **沉淀** | `Flutter-widget-rasterize-export.md` 新增 4 节；`Braoio-20260701-A面索引.md` §Meal Prep Export Preview 全代码化重构 |

**跨项目适用**：所有"多风格导出卡"场景（Steepo/Treloo/Petloo 单卡不适用本条；见 Braoio 差异说明）。

---

## Braoio Gather FAB + Compose/Premium + Moss 弹窗（2026-07-01 · 对话批次 · 本地未 push）

| 项 | 说明 |
|----|------|
| **FAB** | `GradientFabEpyButton` 替换 `FloatingActionButton.extended`（primary 底 + 非 onPrimary 字 → 不可读） |
| **Compose** | 多选食谱：缩略图卡片 + 单圆勾选；底栏 layout 预览 + Continue |
| **Premium** | 网格 tile 选中动画 + 锁/Free/coins；底栏 Use Layout |
| **弹窗** | `showMossConfirmepyDialog` / `showMossCoinShortageepyDialog` / `showMossAlertepyDialog`；Export Preview gate 同步 |
| **沉淀** | `Flutter-ui-layout-pitfalls.md` §Braoio FAB · §Meal Prep polish · §Moss 弹窗 |
| **索引** | `Braoio-20260701-A面索引.md` §Gather FAB + Meal Prep |

---

## 关联

- 批次地图：`1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` §5
- 功能对齐总表：`3_资源/项目功能对齐索引.md`
- Petloo B 面：`1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-B面合包索引.md`
- Braoio B 面：`1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-B面合包索引.md`

---

## Braoio B 面合包 check（2026-07-01）

| 项 | 说明 |
|----|------|
| **合包仓** | `WanFaGuiYi/a_side_packages/Braoio/` · 分支 `*_rename` |
| **初检** | #1 Bonjour/LocalNetwork · #5 丢 UserDefaults · #10 ATT 切 root 顺序 |
| **修复** | `65c8e0f` / `f11e76f` / `38ae4c0` |
| **域名** | `rubyrise.today` 四子域 + `braoioxhk.onelink.me`（用户核对 ✅） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-B面合包索引.md` |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
