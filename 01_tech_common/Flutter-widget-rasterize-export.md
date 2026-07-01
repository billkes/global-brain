# Flutter Widget 离屏导出（WYSIWYG）

> Care Card / 分享图等「预览即导出」场景。跨项目通用。

## Care Card 导出 WYSIWYG

| 项 | 说明 |
|----|------|
| **现象** | 预览正常，导出 PNG 布局错位、文字位置不对、背景被灰块遮住 |
| **根因** | 预览用窄宽（如 340px）+ `AspectRatio` 布局，导出用 900×1200 另一套 widget；或导出 widget 与预览不是同一棵树 |
| **修复** | 预览与导出**共用同一 900×1200 widget**；预览外层仅 `FittedBox` / `SizedBox` 缩放展示，不改内部布局 |
| **适用** | 有模板底图 + 叠字的卡片导出（Nibioy Care Card；同类功能可复用） |

## 离屏 rasterize 要点

| 项 | 说明 |
|----|------|
| **现象** | `RepaintBoundary.toImage` 空白、模板图未加载、首帧尺寸不对 |
| **根因** | Asset 未 precache；`ViewConfiguration` 与目标像素不一致；单帧 flush 未完成 layout |
| **修复** | ① 导出前 `precacheImage` 模板 asset；② `ViewConfiguration` **固定 900×1200**（与 widget 设计尺寸一致）；③ **双帧** `WidgetsBinding.instance.addPostFrameCallback` flush 再 capture |
| **适用** | 所有 RepaintBoundary / `RenderRepaintBoundary.toImage` 导出 |

## 反模式

| 禁止 | 原因 |
|------|------|
| 340px 宽 `AspectRatio` 布局后再 scale 到 900px | 换尺寸后 flex/文字换行与预览不一致 |
| 文字区用 opaque 灰块 `Container` 衬底 | 遮住模板空白区背景；改用透明或半透明 scrim |
| 预览与导出各写一套 `_buildPreview` / `_buildExport` |  inevitable drift；合并为一个 builder |

## 多布局导出卡片须结构差异化

| 项 | 说明 |
|----|------|
| **现象** | Export Studio 四种 layout 仅换边框/装饰，预览几乎一样；审核/演示认为无差异化 |
| **根因** | 同一 Column 结构 + 换色/贴图 |
| **修复** | 每 layout **独立 widget 结构**（如 checklist 竖条 / timeline 横条 / 双列 / stamp grid）；decor 勿 **全卡 bleed**（Embassy 类仅顶 band） |
| **验收** | widget test 覆盖 **每 layout × 多手机宽**，断言无 overflow |
| **案例** | Passoo `wnpau_wn_desk_export_layer.dart` + `summary_card_export_studio_test.dart` |

## Compare 摘要离屏导出（RepaintBoundary + Gal）

| 项 | 说明 |
|----|------|
| **现象** | Compare 页「Share」需导出对比图为相册，clipboard 不符合产品 |
| **修复** | 摘要卡包 **`RepaintBoundary`** → `toImage(pixelRatio: 3)` → **`Gal.putImageBytes`**；按钮文案改为 Export to Photos |
| **适用** | Side-by-side 对比、统计摘要类导出（Passoo Compare View） |

## Steepo 导出摘要卡（单卡 WYSIWYG）

| 项 | 说明 |
|----|------|
| **结构** | **`RisedExportSummaryCard`** 固定 **340px** 宽；`RepaintBoundary` **仅包 card**（预览说明文案在 boundary 外） |
| **内容** | 茶类渐变头（日期 + 参数 + chip）→ 居中 **`score/10`** → flavor 块 → 120 叶照 + 右下 35° 水印 |
| **保存** | `toImage(pixelRatio:3)` → 临时 PNG → **`Gal.putImage`**；progress 2px 在 AppBar bottom |
| **叶照** | 有 `leafPhotoPath` 时 **`initState` resolve**；Save 在 `_risedPhotoLoading` 时 disabled |
| **勿** | 预览/导出两套 widget；Save 时 FutureBuilder 尚未出图 |
| **案例** | `rised_export_preview_layer.dart`（2026-06-30） |

## Treloo Vintage Fit Summary 导出卡（单卡 WYSIWYG）

| 项 | 说明 |
|----|------|
| **结构** | **`VnExportSummaryCardAr`** 固定 **1080×1350**；预览外层 **`FittedBox`** + `RepaintBoundary` 仅包 card；预览区阴影在 boundary **外** |
| **内容** | 模板 frame 底图 → era pill + 标题 → 固定高 hero（用户图 / 参考缩略图）→ 2×2 meta grid → fit tag chips → Notes 左线块 → Treloo + 保存日期 + doodle 水印 |
| **字体** | 导出卡内用 **`TextStyle` + fontFamilyFallback**（勿直接 `GoogleFonts.*`），避免 widget test 无网拉字体失败 |
| **保存** | `precacheImage` 模板/缩略图；`endOfFrame` + `toImage(pixelRatio: 3)` → **`Gal.putImageBytes`** |
| **案例** | `vn_export_summary_card_ar.dart` + `vn_export_preview_ar.dart`（2026-07-01） |

## Petloo Year Compare 双列导出卡（YEAR IN REVIEW · WYSIWYG）

| 项 | 说明 |
|----|------|
| **结构** | **`teqpeComparePreviewqe`** 固定宽 **340**；`RepaintBoundary` 仅包预览卡（阴影在 boundary 外） |
| **数据** | **`TeqpeCompareYearSnapshotqe`** 聚合年维度：moments / photos / activeMonths / tags 合计 / voice / topPet / milestoneTotals / seasonCounts |
| **布局铁则** | **勿 `IntrinsicHeight` + GridView**；照片 **2×3 固定格** + **`LayoutBuilder` 手排 Row/Column**；列 **`SizedBox(height:402)` + `ClipRect`** |
| **溢出策略** | 统计 **99+**；宠物名 **ellipsis**；标签 **最多 2 + `+N`**；图片 **最多 6 + `+N`** |
| **Save** | 10 coins 确认 → `teqpeCaptureWidgetPngqe(_exportKey)` → `Gal.putImageBytes` |
| **案例** | Petloo `teqpe_export_renderqe.dart` · `teqpe_year_compareqe.dart`（2026-07-01 对话批次） |

## 导出门禁：预览不扣费，Save 成功后再扣

| 项 | 说明 |
|----|------|
| **现象** | 进 Export Preview 即扣 free tier / 90 coins；用户预览后返回仍被扣；Save 失败也扣费 |
| **根因** | Detail / Folio 在 **`Navigator.push` 前** 调 `vnConsumeExportGateAr()`；Save 仅 `vnMarkExportSpentAr` 记标签 |
| **修复** | 进预览：只 **`vnCanExportWithoutDialogAr()`** 资格校验（不足弹 Insufficient Coins）；**Save to Photos**：再校验 → 金币路径弹 Confirm → **`Gal.putImageBytes` 成功后** 才 `vnConsumeExportGateAr` + mark spent |
| **顺序** | 先写相册成功，再扣费；扣费前 **`vnWasFreeAr = freeRemaining > 0`** 快照定 label（Free tier / 90 coins） |
| **案例** | Treloo `vn_look_detail_ar.dart`、`vn_silk_folio_ar.dart`、`vn_export_preview_ar.dart`（2026-07-01） |

## 关联

- A 面 checklist #03 占位图替换：`02_audit_risk/a面研发checklist/03-Flutter图片资源对齐/SKILL.md`
- 批次索引：`03_inbox/Nibioy-20260626批次修复索引.md`
- Passoo 全量修复：`03_inbox/Passoo-20260630-A面修复索引.md`
