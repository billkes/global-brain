# cursor-ios-batch 对话沉淀（2026-07-01）

> 来源：87-0701 批次（Treloo / Petloo / Runioy / Braoio）A 面收尾、Git 首次 push、assets 对齐  
> 已提炼至 `01_tech_common/`、`02_audit_risk/`、`03_inbox/*-20260701-A面索引.md`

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

---

## 跨包共性（87-0701）

| 主题 | 沉淀位置 |
|------|----------|
| Assets manifest ≠ lib 路径 | `Flutter-asset-alignment-pitfalls.md` §Petloo；checklist #03 SKILL 常见模式 |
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
| demo_mock import 无效果（cfprefsd / 前台回写） | `02_audit_risk/a面研发checklist/05-Flutter演示mock/SKILL.md` §shared_preferences · §Petloo 标准流程 |
| Git 分功能 commit | Treloo 12 / Petloo 16+1 / Runioy 15 / Braoio 13 |

---

## Petloo UI 精修（2026-07-01 · 对话批次 · 本地未 push）

7 页统一 **ice-blue 卡片 polish**：分区竖条标题、surfaceContainerHighest 表单卡、AppBar 36 方钮、宠物 accent 色条/头像、Coin Store 渐变 IAP、Lane 轮播 scrim + 页码点。空态根因：`TeqpeEmptyZenqe` 在 ScrollView 内未 `minWidth` 撑满。详见 `Petloo-20260701-A面索引.md` §A 面 UI 精修。

---

## 关联

- 批次地图：`01_tech_common/cursor-ios-batch项目地图.md` §5
- 功能对齐总表：`03_inbox/项目功能对齐索引.md`
