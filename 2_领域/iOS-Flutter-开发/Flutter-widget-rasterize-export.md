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
| **Inkloo 案例** | `uyEnsureExportEligiblePj` / `uyPlanExportChargePj` / `uyCommitExportChargePj`（2026-07-02）；详见 §Inkloo Progress Summary 导出 |

## Inkloo Progress Summary 导出（2026-07-02）

| 项 | 说明 |
|----|------|
| **现象** | Script Tab 进预览前 `uyConfirmExportGatePj` 即扣 free/coins；预览返回仍被扣；Save 失败也扣费 |
| **修复** | 拆三门禁：`uyEnsureExportEligiblePj`（进预览只校验）→ `uyPlanExportChargePj`（Save 前确认付费）→ **`Gal` 成功后** `uyCommitExportChargePj` + `uyMarkSheetExportSpentPj`（**2026-07-02 后续已移除 Share / share_plus**） |
| **卡片** | `UyExportSummaryCardPj` 固定 **900×1200**（`uyExportCardWidthPj` / `uyExportCardHeightPj`）；预览 `FittedBox` + `RepaintBoundary` 同一棵树；`precacheImage` + 双帧 flush |
| **反馈** | 免费：`Progress summary saved to Photos · N free exports remaining`；付费：追加 `25 coins used` |
| **入口** | Script Tab `_uyExportFromTabPj` · Template Fill `_uyExportPj` · Sheet Detail AppBar + 底部 CTA |
| **验收** | `flutter test` 41/41；手动：0 free 预览不扣 → Save 确认后才扣 |
| **案例** | `uy_export_preview_view_pj.dart` · `uy_modals_pj.dart` · `uy_app_bloc_pj.dart` |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-导出门禁与导出卡.md` |

## 导出模板 PNG 分工：装饰归图 / 线框归代码

| 项 | 说明 |
|----|------|
| **现象** | 4 种付费 layout 各有背景 PNG，PNG 里**已烘焙**线框、"Weekly Meal Prep" 标题、蔬果装饰；用户加入的 recipe 内容按百分比坐标叠上去，几乎不可能与烘焙线框对齐；轻微换机型/尺寸就漂移；不同 layout 都会犯同样错误 |
| **根因** | 把"卡片结构"塞进背景图 → 动态内容与静态坐标**双源**，永远追不齐；每换一个 layout 就得手调一版坐标 |
| **修复** | **背景图只保留装饰**（角落 sprig / 边缘 olive branch / 纸纹），所有**结构一律 Flutter 画**：<br>① `Container(color: schemeepy.surface)` 底色<br>② `grain_epy_shell_film` @ 6% overlay（复用现有 asset）<br>③ 4 角 `Transform.rotate/scale` 复用 **单个 corner blob**（镜像+旋转 4 次）<br>④ Header 胶囊 / 线框 slot / 内容全部 `Column/Stack/CustomPaint` 绘制 |
| **勿** | 为每 layout 生成一张烘焙线框 PNG；坐标数组硬编码百分比去追 PNG 里的方框 |
| **验收** | widget test 在多手机宽下无 `RenderFlex overflowed`；不同 layout 的骨架**代码路径**独立（`_ClassicGridEpyBody` / `_MagazineStripEpyBody` / `_PantryMosaicEpyBody` / `_SundayTimelineEpyBody`），非同 Column 换背景 |
| **案例** | Braoio Meal Prep Export Preview（2026-07-01 对话批次）：`bepy_meal_epy_preview.dart` `MealLayoutPreviewEpy` |

## 预览 & 选择器共用同一 widget

| 项 | 说明 |
|----|------|
| **现象** | 布局选择器（compose 页 layout strip / premium picker 网格）用**烘焙 PNG 缩略图**；实际 Export Preview 用**代码画的动态卡**；用户在选择器看到的与最终导出**不一样** |
| **根因** | picker thumbnail = `ThumbnailEpyFrame(assetPathepy)` 直接贴模板 PNG；preview 却走另一套动态 widget |
| **修复** | 抽 public `MealLayoutPreviewEpy(layoutepy, entriepyList, compactepy, showHeaderepy)`：<br>• Preview 页 `compactepy: false` + 实际 entries<br>• Compose 页 layout strip `compactepy: true` + 空 entries<br>• Premium picker tile `compactepy: true` + 空 entries<br>picker 传 `entriepyList: const []` 时槽位显示 `+` empty mark，形态与真实结果一致 |
| **勿** | picker 与 preview 各写一套；`ThumbnailEpyFrame(assetPath)` 与代码骨架并存 |
| **案例** | Braoio `_LayoutPreviewEpyStrip` + `_PremiumLayoutEpyTile` 全部换成 `MealLayoutPreviewEpy(compactepy: true)`（2026-07-01） |

## GenerateImage 无法出竖版：竖版卡片强制全代码绘制

| 项 | 说明 |
|----|------|
| **现象** | 让 GenerateImage 出 3:4 竖版背景，**多次**尝试都返回 1536×1024 3:2 横版；`BoxFit.cover` 到 3:4 会**裁掉 50% 宽度**，把两侧角落装饰全裁没 |
| **根因** | 工具默认横版渲染，无 dimension 参数；prompt "Portrait 3:4"、"tall vertical" 均不生效 |
| **修复选择** | 卡片是**竖版 3:4** 时：<br>① **首选** — 装饰全部代码画（Icon + 复用 corner blob PNG + `CustomPaint`），不依赖 GenerateImage<br>② 次选 — `BoxFit.contain` 让横图居中 letterbox（letterbox 与卡片同 cream 底色可无缝），代价是装饰变成中央横带而非四角<br>③ 反模式 — `BoxFit.cover` 强裁装饰、然后叠 Flutter 装饰去补，永远两套坐标 |
| **勿** | 花多轮 prompt 挣扎横→竖；把横图硬 cover 到竖版容器 |
| **适用** | 所有导出卡竖版；广告位 poster 竖版 |
| **案例** | Braoio meal prep card 4 layout 全部弃用 GenerateImage 竖版尝试，改 Flutter 全动态（2026-07-01） |

## 槽位精算：SizedBox + FittedBox 铁律（不截断 + 无 overflow）

> 用户明确要求"文案不能限制行数与省略号溢出隐藏，图片限制框高等等"——即**全文案渲染 + 图片不无限撑高**。

| 步骤 | 实现 |
|------|------|
| ① 拿到 slot 实际空间 | `LayoutBuilder` → `availW = c.maxWidth - pad*2`，`availH = c.maxHeight - pad*2` |
| ② 图片先切固定比例 | `showThumb = thumbPath.isNotEmpty && availH > 44 && availW > 32`；`thumbH = availH * 0.52`（tiny 格 0.42）；用 **`SizedBox(height: thumbH)`** 硬顶，**勿 `Expanded`**（Expanded 会吃掉全部剩余，长标题被挤没） |
| ③ 文字区留 `textH = availH - thumbH - gap` | 外层 **`SizedBox(height: textH)`** 强制不超边界 |
| ④ 文字外套 FittedBox(scaleDown) | ```FittedBox(fit: BoxFit.scaleDown, alignment: Alignment.centerLeft, child: ConstrainedBox(constraints: BoxConstraints(maxWidth: availW), child: Column([Text(softWrap: true), Badge])))``` |
| ⑤ Text 属性 | **`softWrap: true`**，**无** `maxLines`，**无** `overflow: ellipsis`；`FittedBox` 会在内容自然高度 > `textH` 时**等比缩小**，全文案照样看得见 |
| ⑥ 徽章（duration min）与标题同 Column | 一起被 FittedBox 缩放，不会单独溢出 |

**为什么 FittedBox 就能兜底**：`ConstrainedBox(maxWidth)` 让 Text 按 slot 宽自然换行 → Column 计算 intrinsic 高 → FittedBox 若 intrinsic > 容器，按比例 shrink；反之居中展示。

**反模式**：
- `Expanded(child: Image)` + `Flexible(child: FittedBox(child: Text(maxLines: 2, ellipsis)))`：Expanded 吃满高度、图片撑破 slot、文字被截且仍会 RenderFlex overflow
- `Container(height: 固定)` 内堆 `Column + Padding + Text(maxLines: 3)`：只要文字实际 > maxLines，就 ellipsis 丢字；小屏偶发 overflow
- `Column + SingleChildScrollView`：滑动交互不合导出卡场景

**适用**：Bento / grid / strip / mosaic / timeline 所有需要"格子内容自动缩放"的场景；导出卡尤其（因为 `toImage(pixelRatio: 3)` 会放大所有像素，截断的字导出后依旧截断）。

**案例**：Braoio `_FilledSlotEpy` / `_RecipeStripEpy`（`bepy_meal_epy_preview.dart`，2026-07-01）

## 固定浅色导出 frame：字色勿跟 App 深浅主题

| 项 | 说明 |
|----|------|
| **现象** | 深色模式下 Export Preview 与 `RepaintBoundary` 导出 PNG 文字几乎看不见；或 meta chip 深底浅字与 cream 框不协调 |
| **根因** | 模板 PNG **固定浅色**（cream/linen），叠字却用 `Theme.of(context).colorScheme.onSurface` / `textTheme` 默认色 → 深色 App 主题下字变浅色 |
| **修复** | 导出卡 widget 内 **固定墨色常量**（如 `#3D3229` / `#5C4A42`）；chip 固定浅底 `#F5F0E8` + 深字；**仅复用 theme 的 fontFamily/字号**，不跟 colorScheme |
| **画框** | 读 PNG 定 **safe inset**（例：左右 15%、顶 16%、底 10%）；勿叠与图内装饰重复的 Pivot/medallion |
| **案例** | Swaioo `swuva_export_uv_card.dart` + `swuva_checklist_uv_export_tt.png`（20260706）；Nailoo Share 卡 cream footer（20260706） |

## 导出前 precache 用户 UGC FileImage

| 项 | 说明 |
|----|------|
| **现象** | 预览有图，导出 PNG 缺配方/会话缩略图 |
| **根因** | 只 `precacheImage` 模板 asset，未 precache 用户 `FileImage` |
| **修复** | Export Preview `initState` / Save 前对 resolve 后的 **`FileImage` 做 `precacheImage`**；WYSIWYG 同一 card widget；阴影放 boundary 外 |
| **案例** | Bakioo `export-preview-polish` · Wardio `hukess-capsule-export-polish`（2026-07-03） |

## 权限/Gal 失败路径禁止 commit export charge

| 项 | 说明 |
|----|------|
| **现象** | 用户拒绝相册权限或 `Gal.putImage` 失败，仍扣 free/coins |
| **根因** | confirm 后无条件 dispatch charge，未区分 save 结果 |
| **修复** | **仅 `Gal` 成功后再 commit charge**；permission deny / save fail 走 restore；见 `Flutter-permission-runtime-pitfalls.md` |
| **案例** | Inkloo 手动 QA · Fanioo · Paiooi · Wardio permission-runtime（2026-07-02–04） |

## 关联

- A 面 checklist #03 占位图替换：`2_领域/App-Store-审核风控/a面研发checklist/03-Flutter图片资源对齐/SKILL.md`
- 批次索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Nibioy-20260626批次修复索引.md`
- Passoo 全量修复：`1_项目/A-Crush/cursor-ios-batch/合包索引/Passoo-20260630-A面修复索引.md`
- UI 布局踩坑：`Flutter-ui-layout-pitfalls.md` §Braoio moss+cream 一级 Tab 页美化范式

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
