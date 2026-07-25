# Inkloo 详情页字格网格对齐 + 移除 Share（2026-07-02 对话）

> 包：`output/Inkloo-Flutter/Inkloo/`  
> 文件：`uy_sheet_detail_view_pj.dart` · `uy_export_preview_view_pj.dart` · `pubspec.yaml`

---

## 1. Sheet Detail Character Slots 按 Grid Layout 排列

| 项 | 内容 |
|----|------|
| **现象** | 详情页 Character Slots 用 `Wrap` 流式 chip（手机上一字一行像长列表）；上方 stat 已显示 **Grid Layout 4×4**，与填表页空间关系不一致 |
| **填表页权威** | `uy_template_fill_view_pj.dart`：`GridView.builder` · `crossAxisCount: uyGridDensityPj` · `mainAxisExtent: 52` · spacing 8 |
| **修复** | 详情页 `_UySlotChipsPj` → **`_UySlotGridPj`**：同参数 `GridView`；cell **`_UySlotCellPj`**（左上序号 + 居中字；空 slot `(empty)` 描边） |
| **数据** | `characterSlots` 长度可 ≠ `density²`（如 6 字 + 3×3）；末行留空即可 |
| **测试** | `practice_sheet_detail_test.dart`：断言 `Character Slots` · 字元 · `find.byType(GridView)` |

**复用原则**：凡「编辑页 Grid + 详情页只读预览」的书法/字格类产品，详情 slots **必须**与 `gridDensity` 同列数，勿用 `Wrap` 当详情默认。

---

## 2. 移除 iOS Share 分享（保留 Save to Photos）

| 项 | 内容 |
|----|------|
| **范围** | 仅删 **Export Preview 底栏 Share** 与 **`share_plus` 依赖**；**不删** Export Summary 入口 / Save to Photos / 导出门禁 |
| **删除** | `_uySharePj()` · `Share.shareXFiles` · `OutlinedButton('Share')` · `pubspec.yaml` 的 `share_plus` |
| **UI** | 底栏改为 **全宽 `Save to Photos`**（`UyInklooThemePj.uyButtonMinHeightPj`） |
| **门禁** | `uyPlanExportChargePj` / `uyCommitExportChargePj` 仅 **Gal 成功路径**；注释由 Save/Share → Save |
| **测试** | `progress_summary_card_preview_test.dart`：`Share` **`findsNothing`** |

**注意**：AppBar / Script Tab 的 **`shareFromSquare` 图标仍是 Export Summary**（进预览存相册），不是系统分享 sheet。

---

## 关联

- `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md`（本批续跑）
- `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Inkloo Sheet Detail 字格网格对齐
- `2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export.md` §Inkloo Progress Summary 导出
- `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-导出门禁与导出卡.md`（§3 已去 Share）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
