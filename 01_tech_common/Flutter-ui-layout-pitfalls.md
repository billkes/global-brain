# Flutter UI 布局踩坑（跨项目）

> ListView / Welcome / async setState / 详情壳等高频问题。

## ListView 内 Stack 无限高度

| 项 | 说明 |
|----|------|
| **现象** | `RenderFlex children have non-zero flex but incoming height constraints are unbounded`；featured banner 不显示或红屏 |
| **根因** | ListView child 内 `Stack` + **`StackFit.expand`** + `minHeight` / `Expanded`，父级高度 unbounded |
| **修复** | 给 banner 外层 **`SizedBox(height: 160)`**（或固定高度），Stack 内勿 expand 撑满 unbounded 父级 |
| **适用** | Trace Archive / 首页 feed 类列表（Nibioy 等） |

## Welcome 页合规 Continue

| 项 | 说明 |
|----|------|
| **现象** | 未勾选协议仍可 Continue；或背景图文字对比度不足 |
| **根因** | Continue 未绑定 checkbox；全屏图无 scrim |
| **修复** | Privacy / Terms **checkbox** 勾选后才启用 Continue；背景加 **scrim**（渐变/半透明）提升对比度 |
| **适用** | 工具包 Welcome 页（四包共性） |

## async 后 setState 须 mounted

| 项 | 说明 |
|----|------|
| **现象** | `setState() called after dispose()`；Foster form 提交/加载后偶发红屏 |
| **根因** | `await` 返回时 widget 已 dispose |
| **修复** | async 块内 **`if (!mounted) return;`** 再 `setState` / `Navigator` / `showDialog` |
| **适用** | 所有含 async 表单的 StatefulWidget |

## 详情页 detail_shell 共用

| 项 | 说明 |
|----|------|
| **现象** | 多个详情页 AppBar / 滚动 / 底部操作栏重复且不一致 |
| **根因** | 每页 copy-paste 布局 |
| **修复** | 抽 **`detail_shell`**（或本包命名等价物）统一 scaffold、hero、actions slot |
| **适用** | 多实体详情页的工具包 / 图文包 |

## Promo badge 被 Material 裁切

| 项 | 说明 |
|----|------|
| **现象** | IAP 促销角标（`Transform.translate` 溢出）显示不全或被切掉 |
| **根因** | 外层 `Material` 默认 `clipBehavior: Clip.hardEdge` 裁掉 translate 溢出 |
| **修复** | 角标用 **`Stack(clipBehavior: Clip.none)`** 包裹 badge，勿依赖 Material 默认裁剪 |
| **适用** | 内购页促销标签、角标类 UI（Annioo 批次） |

## 热力图点日期勿 auto-load 首条 entry

| 项 | 说明 |
|----|------|
| **现象** | Warm Pad / 日历热力图点某天，同一天多条 entry 时误进第一条的编辑态 |
| **根因** | 选日期后 `auto-load` 列表第一条并 `push` 编辑页 |
| **修复** | 点日期仅刷新当日列表 / 摘要，**不自动打开**任一 entry 编辑；用户显式点条目再进详情 |
| **适用** | 日记 / 热力图类「多条/天」场景（Annioo Warm Pad） |

## Steepo 空态：插图 + 文案 + CTA

| 项 | 说明 |
|----|------|
| **模式** | `RisedEmptyShelfTile` = 插图 + title + subtitle + **主按钮** + 可选 secondary/tertiary 链接 |
| **资源** | 未解锁 → `empty_rrp_state_mark_bf.png`；premium → `rised_void_shelf_premium_mwq.png`（勿回退 `Icons.inventory_2`） |
| **溢出** | 内容包 `SingleChildScrollView` + `ClampingScrollPhysics`（对齐工具包 §13） |
| **案例** | Steepo Pour Desk / Steep Atlas 空态（2026-06-30） |

## 空态「全屏居中」勿用固定 top padding

| 项 | 说明 |
|----|------|
| **现象** | 空态 icon + 文案水平居中但**偏上**，下方留白远大于上方（Silk Folio / 搜索空态等） |
| **根因** | `Padding(padding: EdgeInsets.only(top: 120))` + `Column` 仅把内容从顶部往下推，**不是**视口垂直居中 |
| **修复** | `Center` + `Column(mainAxisSize: MainAxisSize.min)`；副标题加 `textAlign: TextAlign.center` |
| **文档冲突** | 功能文档写「large top padding」时，若产品/UI 验收要求**正中**，以居中为准 |
| **案例** | Treloo `vn_silk_folio_ar.dart` `_VnFolioEmptyAr`（2026-07-01） |

## SingleChildScrollView 内空态/Column 水平贴左

| 项 | 说明 |
|----|------|
| **现象** | 空态组件有 `mainAxisAlignment: center` + `textAlign: center`，但整体仍**贴左上角** |
| **根因** | 竖向 `SingleChildScrollView` 子 `Column` **仅 shrink-wrap 内容宽度**；未占满 viewport 宽，块级内容在 cross 轴默认 **start** |
| **修复** | `ConstrainedBox(constraints: BoxConstraints(minHeight: …, minWidth: constraints.maxWidth))` + `crossAxisAlignment: CrossAxisAlignment.center` |
| **适用** | 共享空态 widget（如 `TeqpeEmptyZenqe`）、ScrollView 内居中表单/CTA |
| **案例** | Petloo `teqpe_shared_widgetsqe.dart` `TeqpeEmptyZenqe`（2026-07-01） |

## Theme pack 换肤须 ColorScheme + 独立 export 边框图

| 项 | 说明 |
|----|------|
| **现象** | 切换主题后 UI 色调不对；导出卡片边框仍是旧主题 |
| **根因** | 仅改 `BorderSide` / 局部色，未切完整 `ColorScheme`；export 预览仍引用单一占位边框 PNG |
| **修复** | 每 theme 定义完整 **`ColorScheme`**（primary / surface / onSurface 等）；**每 theme 独立 export 边框 PNG**（见 #03 资源对齐） |
| **适用** | 多主题皮肤包 + 导出预览（Annioo Theme Pack） |

## Theme pack 换肤须 ColorScheme + 独立 export 边框图

| 项 | 说明 |
|----|------|
| **现象** | 切换主题后 UI 色调不对；导出卡片边框仍是旧主题 |
| **根因** | 仅改 `BorderSide` / 局部色，未切完整 `ColorScheme`；export 预览仍引用单一占位边框 PNG |
| **修复** | 每 theme 定义完整 **`ColorScheme`**（primary / surface / onSurface 等）；**每 theme 独立 export 边框 PNG**（见 #03 资源对齐） |
| **适用** | 多主题皮肤包 + 导出预览（Annioo Theme Pack） |

## push 子页透明 Scaffold 黑屏（非 Tab）

| 项 | 说明 |
|----|------|
| **现象** | 从 Ledger / Desk `Navigator.push` 进详情或设置页，AppBar 正常但主体大块发黑、标签文字看不清 |
| **根因** | 子页 `Scaffold(backgroundColor: Colors.transparent)`，**不在** Shell `GlobalBackground` 子树，透出 Get/路由默认黑底 |
| **修复** | 每个 push 路由根 **`GlobalBackground(child: Scaffold(transparent))`**；勿只修截图 `BoxFit` |
| **适用** | Quotoo `FlPulseDetailMeshYk`、Client/Legal/Data Overview 等（87-0629） |

## 附件截图 pillarbox 黑边

| 项 | 说明 |
|----|------|
| **现象** | 详情页截图两侧/上下纯黑条 |
| **根因** | `BoxFit.contain` + 透明/无底色容器 |
| **修复** | 容器 `color: surfaceVariant` + **`AspectRatio` + `BoxFit.cover`**；预览 Dialog 加 `ColoredBox(surface)` |
| **适用** | 用户媒体预览区 |

## ChoiceChip / FilterChip 选中对比度不足

| 项 | 说明 |
|----|------|
| **现象** | Reseller tier 选中：浅蓝底 + 白字/勾选，几乎不可读；或 M3 **FilterChip** 选中为灰褐底 + 深字（对比度不足） |
| **根因（ChoiceChip）** | `selectedColor: primaryContainer` 默认 label 色对比不够 |
| **根因（M3 FilterChip）** | Material 3 选中态默认用 **`secondaryContainer` / `onSecondaryContainer`**；ColorScheme 未显式定义时 Flutter 自动生成灰褐配对，与视觉锁 `primaryContainer` 不符 |
| **修复（ChoiceChip）** | `selectedColor: primary` + `labelStyle` 显式 **`onPrimary`**；可 `showCheckmark: false` |
| **修复（M3 FilterChip / 主题级）** | ColorScheme 显式设 **`secondaryContainer: primaryContainer`**、**`onSecondaryContainer: onSurface`**；`chipTheme` 设 `selectedColor`、`checkmarkColor: primary`、未选中 `backgroundColor: surfaceVariant` + `side: outline` |
| **适用** | Calm Mark tier / client / mood chips；Treloo Tone Atlas Body Type / Skin Tone / Silk Folio Occasion·Season |
| **案例** | Treloo `vn_visual_theme_ar.dart`（2026-07-01） |

## TweenSequence 勿叠加 easeOutBack

| 项 | 说明 |
|----|------|
| **现象** | `TweenSequence.transform` 断言失败：`'t >= 0.0 && t <= 1.0': is not true`；常在 Widget Inspector / 错误上报栈里反复出现 |
| **根因** | `TweenSequence` 要求输入 `t ∈ [0,1]`；外层 **`CurvedAnimation(curve: Curves.easeOutBack)`** 会 overshoot **> 1.0** |
| **修复** | 弹跳序列已由 `TweenSequence` 分段表达（如 1→0.96→1.02→1）时，**直接 `.animate(_controller)`**，勿再套 `easeOutBack`；若需曲线仅用 `easeOut` 等不 overshoot 的 curve |
| **适用** | 主 CTA bounce 按钮（视觉锁「280ms easeOutBack scale pulse」= 序列本身，非 CurvedAnimation） |
| **案例** | Treloo `VnBounceButtonAr` `vn_shared_widgets_ar.dart`（2026-07-01） |

## ScrollController.animateTo 须 hasClients

| 项 | 说明 |
|----|------|
| **现象** | `ScrollController not attached to any scroll views`（`_positions.isNotEmpty` 断言） |
| **根因** | 空态 / 条件分支下 body 未挂载带同一 controller 的 scroll view，但 AppBar 按钮仍 `animateTo` |
| **修复** | 调用前 **`if (controller.hasClients)`**；或空态改用 reset filter 等非滚动动作 |
| **案例** | Treloo Silk Folio 筛选按钮 + 空 folio（`vn_silk_folio_ar.dart`，2026-07-01） |

## 内联展开面板滚动：ensureVisible 带动画，勿 jumpTo

| 项 | 说明 |
|----|------|
| **现象** | 点网格卡片展开下方 editor 时页面**瞬间跳底**，体验突兀 |
| **根因** | `ScrollController.jumpTo(maxScrollExtent)` + `Scrollable.ensureVisible(..., duration: Duration.zero)` |
| **修复** | 去掉 `jumpTo`；`ensureVisible` 用 **`duration: ~450ms`** + **`Curves.easeOutCubic`**；editor 插入后 **双 `addPostFrameCallback`** 等布局完成再滚 |
| **适用** | CustomScrollView / Sliver 网格 + 底部 SliverToBoxAdapter 内联表单 |
| **案例** | Treloo Tone Atlas `_vnSelectChipAr`（`vn_tone_atlas_ar.dart`，2026-07-01） |

## 内联 editor 重复主 CTA（FAB + 顶部 + 底部）

| 项 | 说明 |
|----|------|
| **现象** | 展开内联表单后同屏出现 **2～3 个**相同文案主按钮（如「Save to Silk Folio」） |
| **根因** | 迭代叠加：editor 内标题下 CTA + footer CTA；Shell 层 **`floatingActionButton`** 再绑同一回调；或为 FAB 预留 `SliverPadding(bottom: 96)` |
| **修复** | 对照 **视觉蓝图 / 功能文档** 只保留 **一处** footer 主 CTA；删 FAB 与 editor 顶部重复；缩减底部 padding |
| **测试** | `find.text('Save …')` 应 **`findsOneWidget`**；长表单须 **`ensureVisible`** 再 tap（footer 在屏外） |
| **适用** | 网格 + Sliver 内联 editor 工具包（Treloo Tone Atlas 等） |
| **案例** | Treloo `vn_tone_atlas_ar.dart`（2026-07-01） |

## hero doodle / 装饰贴纸 → GlobalBackground 半透明水印

| 项 | 说明 |
|----|------|
| **现象** | 各页角落 `Positioned` 贴 doodle（64px、opacity 10–12%），用户反馈几乎不可见；或同一资源多处重复 |
| **根因** | 视觉锁 `heroVisualMotif` 按 **corner accent** 实现，未上升到 Shell 背景层；Tab 页 `Scaffold(transparent)` 仅透出 grain，不含 doodle |
| **修复** | 在 **`VntarGlobalBackground`（或本包等价物）** 统一 Stack：<br>① `ColoredBox(surface)`（防透明壳黑屏）<br>② grain `BoxFit.cover` @ 4–6%<br>③ 居中 doodle `LayoutBuilder` + `shortestSide * 0.65–0.75` @ **15–18%**（light）/ **12–14%**（dark）<br>Tab / Welcome / 主要 push 页根包一层 + **`Scaffold(backgroundColor: transparent)`**；**删除**各页 `Positioned` 角落 doodle |
| **勿** | 各 Tab 子页再叠一层 background；Splash 全屏 scrim 页可省略局部 doodle（父级已铺） |
| **适用** | 视觉锁含 `heroVisualMotif — Hand-drawn doodle accents` 的工具包（Treloo 衣架线稿等） |
| **案例** | Treloo `vntar_global_background.dart` + `vn_tab_shell_ar.dart`（2026-07-01） |

## bottom sheet 内 TextField 红屏

| 项 | 说明 |
|----|------|
| **现象** | Tier 编辑 sheet 关闭或 hot reload 后 `TextEditingController was used after being disposed` |
| **根因** | `await showModalBottomSheet` 后立即 dispose；或 hot reload 时 sheet 动画未结束 |
| **修复** | sheet 独立 **StatefulWidget**；`hkpemDeferDialogControllerDisposal(routeAnimation, ctrls)`；`SingleChildScrollView` 防键盘 overflow |
| **适用** | Quotoo `fl_tier_editor_mesh_yk.dart`（与 #06 dialog 同族） |

## A 面二级页 polish 范式（批次内）

| 项 | 说明 |
|----|------|
| **模式** | GlobalBackground + 标题说明 + 数量徽章 + 圆角卡片行 + 空态 `FlrykImageBox` + 底部 **ElevatedButton**（替代浅色 FAB） |
| **适用** | Client Names / Legal / Data Overview / Tier Presets / Export History |

## AnimatedContainer：circle + borderRadius 同时 lerp

| 项 | 说明 |
|----|------|
| **现象** | 录制/FAB morph 切换时崩溃：`'shape != BoxShape.circle \|\| borderRadius == null'` |
| **根因** | 同一 `AnimatedContainer` 的 `BoxDecoration` 在帧间 lerp `shape: circle` 与 `borderRadius != null` |
| **修复** | 去掉 `shape`，**仅用 `borderRadius`**（圆：`BorderRadius.circular(边长/2)`；方角：`AppRadius.sm`） |
| **校验** | 批次：`cursor-ios-batch/docs/Flutter常见陷阱.md` §1、`data/evolution/error-catalog.json` → `flutter_ui` |
| **允许** | 静态 `Container` 可用 `shape: BoxShape.circle`（无 `borderRadius`） |

## Tab Shell FAB 不在 bottomNavigationBar 上方（跨层级定位）

> **高频、易误判、曾反复踩坑**（Knitio Stitch Loop 2026-06-30；同类 PageView + 自定义 segment bar 架构至少出现 3 次）。

| 项 | 说明 |
|----|------|
| **现象** | FAB 悬在屏幕中下部，与底部导航栏之间有大段空白（约一张卡片高）；`Positioned(bottom: 16)` 已写仍无效；背景纹理铺满全屏，误以为「容器已经到底」 |
| **误判** | ① 以为列表 `padding-bottom: 100` 是主因；② 以为 `MediaQuery.removePadding` / 去掉 SafeArea 即可；③ 在 **PageView 子页 Scaffold** 里用 `Stack + Positioned` 或自定义 `FloatingActionButtonLocation` 微调 inset |
| **根因（层级）** | FAB 与底部导航 **不在同一 Scaffold 布局系统**：<br>`Column → Expanded → Stack → Positioned(FAB)` 与 `Column → SafeArea(segmentBar)` 是兄弟节点。Flutter **不会**自动把前者 FAB 贴到后者导航上方。<br>外层 `Stack` 背景（grain/纹理）**全屏铺底**，透明 Tab 页透出背景，造成「内容区已到底」的假象；实际 FAB 的参考系可能是 **PageView 子页/内容高度**，而非 segment bar 顶边。 |
| **伴随现象** | 列表条目少时，文档流在 FAB 附近「结束」，下方仍是可滚动/可透视的空白——这是 **短内容 + 满高 viewport** 的正常留白，与 FAB–导航间距问题是两回事。 |
| **错误修法（无效或反复）** | Tab 内 `Scaffold.floatingActionButton`；`Expanded` 内 `Stack` + `Positioned(bottom: N)`；仅改 `FloatingActionButtonLocation.getOffset`；只减列表 bottom padding |
| **正确修法** | **Shell 层单一 `Scaffold`**，三件套同屏：<br>`body: PageView(...)`<br>`bottomNavigationBar: segmentBar`（或 `NavigationBar`）<br>`floatingActionButton: 条件 FAB`<br>`floatingActionButtonLocation: FloatingActionButtonLocation.endFloat`（默认）<br>Flutter `_ScaffoldLayout` 会把 FAB **自动抬到 bottomNavigationBar 之上**（标准 margin ~16）。 |
| **结构示意** | ✅ `Scaffold(body, bottomNavigationBar, floatingActionButton)`<br>❌ `Column(Expanded(Stack(PageView, Positioned FAB)), segmentBar)` |
| **排查清单** | 1. FAB 与 nav 是否同一个 `Scaffold`？<br>2. FAB 是否仍在 `PageView` 某一子页内？<br>3. 是否有多层 `Scaffold` 嵌套导致 body 高度被压缩？<br>4. 空白是 **FAB↔nav** 还是 **最后一条列表↔FAB**？（后者短列表正常，加 `SliverFillRemaining` 仅影响滚动观感）<br>5. 改 Shell 结构后须 **Hot Restart**，非 Hot Reload |
| **适用** | Story / PageView + 自定义底部 segment bar + Tab 级 FAB（Knitio `YsMainShellLk`、同类工具包 Tab 架构） |
| **案例** | `Knitio-Flutter` `ys_main_shell_lk.dart`：`Observer → Scaffold(body: PageView, bottomNavigationBar: _YsStorySegmentBarLk, floatingActionButton: YsStitchAddPatternFabLk)` |

## Shelf Bento 已完成卡片 Column 溢出（固定高度 + displayLarge）

| 项 | 说明 |
|----|------|
| **现象** | Pattern Shelf「Finished」小格 `RenderFlex overflowed by ~17px`；约束约 `h=70`（100px 行高 − padding） |
| **根因** | `SizedBox(height: 100)` 内 Column 堆 chip + `displayLarge` 难度字母 + 日期，超出固定高度 |
| **修复** | 改紧凑布局：chip + **pattern 标题**（最多 2 行）+ 日期；减小 finished  tile padding；勿用大号 display 字 |
| **案例** | Knitio `ys_shelf_home_lk.dart` `_ysBentoTileLk`（commit `34de778`） |

## Boot Splash 品牌块居中

| 项 | 说明 |
|----|------|
| **现象** | Splash chips + 品牌标题/副标题视觉偏左或偏上，非屏幕正中 |
| **根因** | 使用 `Column` / `Stack` + `Positioned` 但未对品牌区 `Center`；文案缺 `textAlign` |
| **修复** | chips + 品牌块外包 **`Center`**；标题/副标题 **`textAlign: TextAlign.center`** |
| **案例** | Passoo `wnpau_wn_splash_layer.dart`（2026-06-30）；Steepo `rised_splash_layer.dart`（2026-06-30） |

## Boot Splash hero 方图硬边 + 上下留白

| 项 | 说明 |
|----|------|
| **现象** | hero 等比 `contain` 浮在背景中央，上下大片死区；chip 贴左上角；标题叠在图上难读 |
| **根因** | hero 未进卡片容器；chip 用 `Align(topLeft)`；品牌文案与 hero 未垂直分区 |
| **修复** | hero 进 **圆角卡片 + 阴影 + 底渐变 scrim**；chip/字标/副标题 **居中 Column**；背景加 **grain + 暖色光晕**；字标可用 `ShaderMask` 渐变 |
| **案例** | Steepo `rised_splash_layer.dart`（2026-06-30） |

## Bottom sheet 列表对比度不足（Compare 选案等）

| 项 | 说明 |
|----|------|
| **现象** | Modal bottom sheet 副标题、占位行、进度条、主按钮在浅色底上几乎看不清 |
| **根因** | 统一用 `outline` 低 alpha 或未给 placeholder 底色 |
| **修复** | 副标题略提亮；列表 tile 加 **subtitle**；进度条 track/value 对比加强；渐变按钮用 **primary/onPrimary** 而非浅 tint |
| **案例** | Passoo `wnpau_wn_rack_sheets.dart` Compare cases picker |

## Boot Splash 勿写死深色（与 ThemeMode.system 统一）

| 项 | 说明 |
|----|------|
| **现象** | 系统浅色模式下 Splash 仍深蓝底（用户误以为 App 默认深色） |
| **根因** | `YsBootFlowLk` 背景/字标写死 `#0A0E1A` / `Colors.white` 渐变，未读 `Theme.of(context)` |
| **修复** | 背景用 `colorScheme.surface → primaryContainer` 渐变；字标 `onSurface → primary`；副标题 `outline` |
| **案例** | Knitio `ys_neon_theme_lk.dart` `ysSplashGradientLk` / `ysWordmarkGradientLk` + `ys_boot_flow_lk.dart` |

## Tab 页 hero 图溢出到屏幕角（Positioned 负偏移）

| 项 | 说明 |
|----|------|
| **现象** | 每个 Tab 页左上角/右上角出现独立小方图，像异常浮层，遮挡状态栏 |
| **根因** | ① hero 用 `Stack` + `Positioned(left/right: -20)` 且占位 PNG 带 opaque 底；② 小图贴角无裁剪 |
| **修复** | 抽 **`RisedTabHeroBand`**：紧凑单行（装饰 **52×40 固定槽** + 标题 Row）；**`RisedIsoHeroGraphic`** 程序化等距装饰（勿用错误占位 PNG）；**`SafeArea(top)`** 非沉浸状态栏；`ClipRect` + `FittedBox` 防文案叠图 |
| **案例** | Steepo `rised_tab_hero_band.dart` / `rised_iso_hero_graphic.dart`（2026-06-30） |

## Steepo 导出摘要卡视觉不足

| 项 | 说明 |
|----|------|
| **现象** | Export Preview 卡片像表单堆叠，水印贴照片角、层次弱 |
| **修复** | 抽 **`RisedExportSummaryCard`**：茶类渐变顶栏 + 居中金 **`X/10`** + flavor 引用块 + 1:1 叶照 + 右下 **35° STEEPO 印章**；预览页 Barlow 标题 + 渐变 Save |
| **WYSIWYG** | **`RepaintBoundary` 只包 card widget**（勿包 FittedBox 缩放层）；`toImage(pixelRatio: 3)` → `Gal.putImage` |
| **叶照** | `initState` 预 resolve 路径；**加载完成前禁用 Save**，避免导出缺图 |
| **案例** | Steepo `rised_export_preview_layer.dart`（2026-06-30） |

## Steepo 趋势图柱在固定高度 Column 溢出

| 项 | 说明 |
|----|------|
| **现象** | Steep Atlas / Compare recap：`RenderFlex overflowed by ~2–21px on the bottom` |
| **根因** | 柱顶分数 `Text` + `SizedBox` + `Container(height: score×18)` 总和 **超过** 外层 `SizedBox(height: 112)` |
| **修复** | 柱高 **`clamp(18~90)`** 且系数约 **`score×17`**；或略增容器高；**勿**在柱 Column 再叠 trophy 图标占高 |
| **验收** | `risedPumpAtAllPhoneSizes` + `takeException() isNull` |
| **案例** | `rised_steep_atlas_layer.dart`、`rised_session_detail_layer.dart` Compare recap（2026-06-30） |

## Compare 双列窄宽 metric Row 溢出

| 项 | 说明 |
|----|------|
| **现象** | 两列 `Expanded` 对比卡宽约 115px 时，`Temp · 100°C` 一行 **横向溢出 50px+** |
| **修复** | metric 改 **Column**：上行 icon+label，下行 value；茶名 **`maxLines:1`**；VS 圆 **`32×32`** |
| **案例** | Steepo `RisedScoreCompareLayer` / `_RisedCompareMetricRow`（2026-06-30） |

## 表单保存后 pop 须 await Bloc 异步 upsert

| 项 | 说明 |
|----|------|
| **现象** | Save 后立刻 `Navigator.pop`，回到列表 **仍空态**；widget test 找不到 Recent brews |
| **根因** | `Bloc.add(UpsertEvent)` 异步写 prefs + reload，pop 早于 `emit` |
| **修复** | `add` 后 **`await bloc.stream.firstWhere`**（匹配 `sessionId` + `updatedAt`）再 snack + pop |
| **导航** | Pack Detail **Apply** 用 `pushReplacement` → Save pop 回到 **Preset Packs**，非 Detail |
| **导出** | 保存 pop 后从 Pour Desk **Recent brews** 再进 Edit → Export |
| **案例** | Steepo `rised_brew_sheet_layer.dart` `_risedSave`（2026-06-30） |

## Steepo A 面 Tab 内页美化模式（批次 87-0630）

| 页 | 要点 |
|----|------|
| Gem Store | 余额渐变卡、Regular 网格、Limited Promo 内嵌 DEAL 角标 + `FittedBox` 防溢出 |
| Brew Sheet | 分区黄线标题、茶类色芯片、渐变 Save |
| Preset Packs | 分组吸顶、真实头图行卡 |
| Filter Sheet | 茶类色芯片网格 + 渐变 Apply |
| Quiet Shelf | 余额卡；**勿** hero 右上角装饰图；`SafeArea(top)` |
| Premium Unlock | Hero 预览卡 + 特性列表；**临时代码** `kDebugMode` + `risedDebugUnlockPremium()` |
| Pour Desk / Atlas | 渐变 CTA、头图 preset 条、Atlas 统计卡 + 圆角柱图、会话行卡 |
| Session Detail / Compare / Export / Voice | 分区卡片、VS 对比、WYSIWYG 导出卡、录音 sheet 光晕麦 |

## Treloo / Provider 批次 Coin Store 美化（87-0701）

| 项 | 说明 |
|----|------|
| **余额卡** | `primary`→`primaryContainer` 渐变 + 阴影；`Your Balance` caption；**`AnimatedSwitcher`** 数字；刷新 IconButton |
| **分区标题** | 左侧 4×18 `primary` 竖条 + `titleMedium`（Standard Packs / Limited Offers） |
| **Regular 网格** | 2 列 squircle 卡 + `outline` 40% 边框；左上金币 icon 槽 + 加粗 coins；底部 **渐变价格按钮**（`Ink` + `FittedBox` 防溢出） |
| **Limited Promo** | 横向 **`SingleChildScrollView` + `Row`**（勿嵌套第二个 `ListView`，见下条）；卡宽固定；**`Stack(clipBehavior: Clip.none)`** + 角标 `Deal`（`tertiary`） |
| **促销卡高度** | 横向 `Row` 子项须 **`SizedBox(width: W, height: H)`** 包住 Stack；**禁止**在无高度约束的 Row 里用 `height: double.infinity` → 子树不布局 / widget test 找不到 `Deal` |
| **购买锁定** | `purchaseInProgress` 时：返回、刷新、全部 Buy **disabled**；overlay 仍用 `VnPurchaseOverlayAr` / `ModalBarrier` |
| **查询失败** | 内嵌 error banner + Retry（`try/catch/finally` 清 querying，见 #07） |
| **Widget test** | 美化后内容变高：用 **`scrollUntilVisible(find.text('Limited Offers'), …)`** 替代固定 `drag(..., -500)` |
| **案例** | Treloo `vn_coin_store_ar.dart`（2026-07-01）；商品 Thrift00–19 |

## Navigator.push 前 clear 状态 → 路由 builder RangeError

| 项 | 说明 |
|----|------|
| **现象** | 对比页 / 详情页红屏 `RangeError (length): Invalid value: Valid value range is empty: 0`；栈指向 `MaterialPageRoute.buildContent` 闭包内 `list[0]` |
| **根因** | `Navigator.push` 后**立刻** `setState` + `selectedIds.clear()`；`MaterialPageRoute` **懒构建**，builder 执行时列表已空 |
| **修复** | 跳转前 **`final id = list[i]` 存局部变量** → `setState/clear` → `push` 闭包只用局部变量；或 `push(...).then((_) => clear)` |
| **勿** | 在 route builder 内读会被 push 同步清空的 mutable 状态 |
| **案例** | Treloo `vn_silk_folio_ar.dart` `_vnOpenCompareAr` → `VnCompareLaneAr`（2026-07-01） |

## pushNamed 未注册路由 → Insufficient Coins 跳转失败

| 项 | 说明 |
|----|------|
| **现象** | 点对话框「Go to Store」红屏：`Could not find a generator for route RouteSettings("/store", null)` |
| **根因** | 批次 Agent 在 `VnRouteMapAr` 定义 path 常量，但 `MaterialApp` **未配** `routes`/`onGenerateRoute`；其它页已用 **`MaterialPageRoute` 直 push Widget** |
| **修复** | 与 Thrift Desk 一致：`Navigator.push(MaterialPageRoute(builder: (_) => const VnCoinStoreAr()))`；**勿**单独 `pushNamed` 除非 App 根已注册 |
| **反模式** | `vnOnGenerateRouteAr` default 返回 `SizedBox.shrink()` — 仍算「无有效路由」 |
| **案例** | Treloo `vn_dialog_set_ar.dart` `vnShowInsufficientCoinsAr`（2026-07-01） |

## Treloo Compare Picks 双列美化（87-0701）

| 项 | 说明 |
|----|------|
| **现象** | 对比页裸 `Row` + 纯文本标签，主图高度不一、Fit Tags 逗号长串、无卡片层次 |
| **修复** | 每列 **squircle 卡片**（`surfaceContainerHighest` + 阴影）；**固定 168px** 主图 `BoxFit.cover`；era pill + title；Fit Tags **chip Wrap**；Occasion/Season **双 meta tile**；Notes 左强调线；中间 **圆形 compare 图标 + 竖线** |
| **固定尺寸卡** | 1080×1350 类导出卡内 meta 用 **2×2 grid** 勿 4 列单行（窄 cell overflow）；hero 用 **固定 height** 勿全宽 `AspectRatio 4:3` |
| **案例** | `vn_compare_lane_ar.dart`、`vn_export_summary_card_ar.dart`（2026-07-01） |

## GestureDetector 全页 dismiss 键盘 → 吞 Save/CTA 首击

| 项 | 说明 |
|----|------|
| **现象** | Tone Atlas 填 Notes 后点 **Save to Silk Folio** 无反应；需点两次或完全无效 |
| **根因** | `vnKeyboardDismissShellAr` 用 **`GestureDetector(onTap: unfocus)`** 包住整页 Scaffold；TextField 聚焦时首击进 gesture arena 仅 dismiss 键盘 |
| **修复** | Tab 内页 rely **`ScrollViewKeyboardDismissBehavior.onDrag`**，**勿**再包全页 GestureDetector；主 CTA 内 tap 前 **`FocusManager.instance.primaryFocus?.unfocus()`** |
| **案例** | Treloo `vn_tone_atlas_ar.dart` 去掉 shell；`VnBounceButtonAr._vnHandleTapAr`（2026-07-01） |

## 异步 Save 静默 guard（筛选可选 vs 保存必填）

| 项 | 说明 |
|----|------|
| **现象** | 用户未选 Body Type / Skin Tone 仍可展开 chip editor，点 Save **无任何反馈** |
| **根因** | `vnFilterChipsAr` 空筛选项仍返回全部 chip，但 `_vnSaveLookAr` 开头 `if (body.isEmpty \|\| skin.isEmpty) return` |
| **修复** | 保存时 **回退** `vnChipAr.vnBodyTypesAr.first` / `vnSkinTonesAr.first`；仍无法解析则 **SnackBar** 提示；勿 silent return |
| **案例** | Treloo `vn_tone_atlas_ar.dart` `_vnResolveBodyTypeForSaveAr`（2026-07-01） |

## Treloo Silk Folio 瀑布流美化（87-0701）

| 项 | 说明 |
|----|------|
| **筛选** | Occasion / Season **labelSmall 标题行** + `FilterChip`（对齐 Tone Atlas `_VnChipRowAr`）；filter 图标有筛选时 **primary 高亮**，点击 **重置为 All** |
| **摘要** | `N looks saved` / `N of M looks` + **Filtered** pill |
| **卡片** | `surfaceContainerHighest` + 轻 shadow；era + season 行；**titleSmall** 参考名；body/skin/occasion **tag pill**；圆形 chevron；compare 选中 **primary 描边** |
| **单条** | Masonry 仅 1 条时左偏空荡 → **`Align` + `ConstrainedBox(maxWidth: 240)`** 居中 |
| **空态** | 圆角容器 + 圆形 primaryContainer icon 底（保留文案 `Your folio is quiet`） |
| **案例** | `vn_silk_folio_ar.dart`（2026-07-01） |

## Treloo Look Detail 分区卡片（87-0701）

| 项 | 说明 |
|----|------|
| **背景** | push 子页 **`VntarGlobalBackground` + `Scaffold(transparent)`**（与 Tab Shell 水印一致） |
| **Hero** | 4:3 cover + 左下 era pill；有 user photo 优先 file，否则 reference thumbnail |
| **分区** | `_VnDetailSectionCardAr`：Fit Profile / Occasion+Season meta tile / Notes / Voice / Media Actions / footer |
| **预览** | Reference **始终**显示（默认 bundled thumb）；Mirror 无图时 **占位 icon + No photo yet**（勿 `SizedBox.shrink`） |
| **Actions** | Attach 全宽 + Mirror/Record 并排；squircle OutlinedButton |
| **案例** | `vn_look_detail_ar.dart`（2026-07-01） |

## Detail 页 Reference / Mirror 双源选图

| 项 | 说明 |
|----|------|
| **需求** | Reference 与 Mirror **均可**拍照或相册，勿按钮硬绑单一 `ImageSource` |
| **模式** | `showModalBottomSheet<ImageSource>`：`Take Photo` / `Choose from Library` → 共用 `_vnAddPhotoAr(vnForMirrorAr:)` |
| **权限** | 按选中源 **`Permission.camera`** 或 **`Permission.photos`**；camera pick 包 try/catch → `Camera unavailable` |
| **SnackBar** | reference → `Photo attached`；mirror → `Mirror photo saved`（字段 `vnPhotoRelativePathAr` / `vnMirrorPhotoRelativePathAr`） |
| **案例** | Treloo `vn_look_detail_ar.dart`（2026-07-01） |

## Coin Store 促销行 ListTile overflow

| 项 | 说明 |
|----|------|
| **现象** | IAP 页 promo 行 `RenderFlex overflowed`（trailing 文案 + 按钮挤在一行） |
| **根因** | `ListTile.trailing` 内 **Row 无 Flexible**，窄屏 trailing max width 受限 |
| **修复** | 改 **`Padding` + `Row`**：`Expanded/Flexible` 包文案，`TextOverflow.ellipsis`；按钮 `mainAxisSize: min` |
| **案例** | Braoio `bepy_coin_epy_store.dart` promo 行（2026-07-01） |

## 装饰 blob Stack 溢出屏幕

| 项 | 说明 |
|----|------|
| **现象** | Welcome / Atlas 页测试或真机边缘出现 **黄色 overflow 条**；`CornerEpyBlob` 画在 Stack 外 |
| **根因** | `Stack` 默认 **`clipBehavior: Clip.hardEdge` 未设** 或子组件 translate 超出 |
| **修复** | 含装饰 blob 的 **`Stack(clipBehavior: Clip.hardEdge)`** |
| **案例** | Braoio welcome / atlas / search（2026-07-01） |

## BottomSheet 底栏双按钮 overflow

| 项 | 说明 |
|----|------|
| **现象** | Daily Prompt 等 sheet 底部 Copy/Save **同一 Row** 在 375 宽溢出 |
| **根因** | 两枚 `FilledButton` + 间距固定宽度超 parent |
| **修复** | 底栏改 **`Column`**：主 CTA 全宽；次操作 `OutlinedButton` 全宽或 `Wrap` |
| **案例** | Braoio `bepy_search_epy_layer.dart` Daily Prompt 区（2026-07-01） |

## PageView 轮播卡：固定高度 + AspectRatio Column 纵向溢出

| 项 | 说明 |
|----|------|
| **现象** | Lane Scroll / Story carousel：`RenderFlex overflowed by ~50px on the bottom`；约束约 `w=380, h=200` |
| **根因** | 外层 **`SizedBox(height: 200)`** 包 `PageView` 卡片，内层 **`Column` + `AspectRatio(16/9)`** 按**卡片宽度**算图高（~213px），再加 `Padding` + 日期文案，总高 > 200 |
| **误判** | 只加 `ClipRect` 或略增 carousel 高度——能消黄条但图仍被裁或各屏不一致 |
| **修复** | 去掉 `AspectRatio`；图片区改 **`Expanded`** 占 Column 剩余高度（`_storyImageqe` 仍 `BoxFit.cover`）；文案 **`maxLines: 1` + `TextOverflow.ellipsis`** |
| **适用** | `viewportFraction` PageView、固定高度 story/banner 卡、Column 堆「大图 + 单行 caption」 |
| **案例** | Petloo `teqpe_lane_scrollqe.dart` `_storyCardqe`（2026-07-01） |

## DropdownButton value 不在 items 中（红屏 assertion）

| 项 | 说明 |
|----|------|
| **现象** | 红屏：`There should be exactly one item with [DropdownButton]'s value: 2025`；`dropdown.dart` assertion |
| **根因** | **`initState` 与 `build` 年份列表不一致**：无数据时 state 设 `_yearB = now.year - 1`，但 `build` 空列表 fallback 只加了 `now.year`；或 store 更新后选中值已不在 `yearsPresent()` |
| **修复** | ① 空数据 fallback 同时含 **`[now - 1, now]`**；② 渲染前 **`resolve`**：若 `!items.contains(value)` 则回退 `items.last` / 倒数第二项；③ **`value` 用解析后的局部变量**，勿直接绑可能过期的 state |
| **Row 内溢出** | 另见产品要求：`DropdownButtonFormField` 在 `Row` 内须 **`isExpanded: true`** |
| **案例** | Petloo `teqpe_year_compareqe.dart` Year Compare 双下拉（2026-07-01） |

## IntrinsicHeight + GridView/shrinkWrap 红屏（Compare 预览卡）

| 项 | 说明 |
|----|------|
| **现象** | Compare years 预览区空白；`RenderShrinkWrappingViewport does not support returning intrinsic dimensions`；栈指向 `IntrinsicHeight` |
| **根因** | `IntrinsicHeight` 包 `Row(crossAxisAlignment: stretch)`，子列内 **`GridView.builder(shrinkWrap: true)`**（lazy viewport）须算 intrinsic height → 断言失败 |
| **修复** | ① **去掉 `IntrinsicHeight`**，Row 用 `crossAxisAlignment: center` 或固定高列 ② 照片墙改 **`LayoutBuilder` + 固定 `Row`/`Column` 网格**（勿 shrinkWrap GridView）③ 固定高容器内 cell 尺寸取 **`min(宽算, 高算)`** |
| **适用** | 双列对比卡、导出预览、任何「等高列 + 内嵌网格」 |
| **案例** | Petloo `teqpe_export_renderqe.dart` `teqpeComparePreviewqe`（2026-07-01 对话批次） |

## Year Compare 导出卡：固定高 + 数据封顶（Petloo）

| 项 | 说明 |
|----|------|
| **需求** | 年度对比卡信息密度高但**高度恒定**；统计/标签/图片不可撑破或换行溢出 |
| **列高** | 每列 **`SizedBox(height: 402)`** + 内层 **`ClipRect`** |
| **统计数** | `_compareFormatCountqe`：> **99** 显示 **`99+`**；主指标 / mini stat 外包 **`FittedBox(scaleDown)`** |
| **Top pet** | **`maxLines: 1` + `TextOverflow.ellipsis` + `softWrap: false`** |
| **里程碑标签** | 最多 **2** 个 chip；label **8 字截断**；超出类型 **`+N`** 小 chip；chip 内 count 同样 99+ |
| **季节柱** | 固定 **`SizedBox(height: 32)`** + 柱区 `Expanded` |
| **照片** | 固定 **2×3 = 6** 张（`teqpeCompareMaxPhotoDisplayqe`）；网格区 **`height: 72`**；余量 **`+N`**（99+ 封顶）；空槽占位 icon |
| **快照数据** | `TeqpeCompareYearSnapshotqe`：moments / photos / activeMonths / milestoneTotal / voice / topPet / milestoneTotals / seasonCounts |
| **视觉** | 外框深色渐变 +「YEAR IN REVIEW」；内列白卡 + VS 徽章 |
| **案例** | Petloo `teqpe_export_renderqe.dart` · `teqpe_year_compareqe.dart`（2026-07-01 对话批次） |

## Petloo A 面 ice-blue 二级页美化范式（87-0701 · Phase 精修）

> 前缀 `teqpe` · Provider · 视觉锁 radius **2→4** 卡片 · `TeqpeIceThemeqe` primary `#2E6F94`

| 模式 | 实现要点 |
|------|----------|
| **分区标题** | 左 **4×20 `primary` 竖条** + `titleMedium`（`_sectionHeaderqe`） |
| **表单/信息卡** | `Material(surfaceContainerHighest)` + `BorderRadius.circular(4)` + `outline` 65% 描边 + `padding: 16` |
| **AppBar 操作** | 36×36 **`primaryContainer`** 圆角方钮 + `outline` 边框（Compare / Export / Delete 等） |
| **宠物 accent** | 列表/Chip 用 **`Color(pet.accentColorqe)`** 头像首字母；行卡左 **4dp 色条** |
| **Milestone 展示** | 与 Log 页共用 icon 表（Playtime/Grooming/…）；详情 ON=**success 色 pill + ✓**；Board tally **count>0 高亮** |
| **底部主 CTA** | `Column` + `Expanded(SingleChildScrollView)` + **`SafeArea` 全宽 `FilledButton`**（Manage Pets / Log Moment） |
| **Coin Store** | 渐变余额卡 + **`AnimatedSwitcher`** 数字；Regular **2 列网格** + 渐变 Buy；Promo 横滑 + 折扣 %；查询中 **shimmer** |
| **Lane Scroll 轮播** | 固定高 PageView；图区 **`Expanded` + `Stack` 底渐变 scrim** 叠 pet 名；多页 **圆点指示器**；archive 行对齐 Milestone Recent |
| **空态** | 复用 **`TeqpeEmptyZenqe`**（见上条 minWidth 居中） |

| 页 | 文件 |
|----|------|
| 空态居中 | `teqpe_shared_widgetsqe.dart` |
| Manage Pets | `teqpe_manage_petsqe.dart` |
| Log Moment | `teqpe_log_momentqe.dart` |
| Moment Detail | `teqpe_moment_detailqe.dart` |
| Milestone Board | `teqpe_milestone_boardqe.dart` + `TeqpeIndexTileqe` |
| Lane Scroll | `teqpe_lane_scrollqe.dart` |
| Coin Store | `teqpe_coin_storeqe.dart` |
| Tab Shell 底栏 | `teqpe_shell/teqpe_tab_railqe.dart` |
| Collage Pin Board | `teqpe_collage_boardqe.dart` |
| Add Pin Sheet | `teqpe_add_pin_sheetqe.dart` |
| Year Compare | `teqpe_year_compareqe.dart` |
| Year Compare Export | `teqpe_export_renderqe.dart` `teqpeComparePreviewqe` |
| Yearly Recap Export | `teqpe_export_renderqe.dart` |

**易错**：`TeqpeMilestoneTogglesqe.activeCountqe` 是 **方法** `activeCountqe()` 非 getter；旧 Flutter 用 **`withOpacity`** 勿写 `withValues`；async 后读 `context` 须 **`mounted`**。

**验收**：`flutter test test/pages/* test/flows/main_tool_flow_test.dart`；Lane Scroll 仍遵守 §PageView 轮播卡（图 `Expanded` 勿 AspectRatio 撑破固定高）。

## Helm pill 按钮窄宽溢出

| 项 | 说明 |
|----|------|
| **现象** | `RenderFlex overflowed` on `Row` inside pill button；dialog 双按钮、横向 pill 行、Tab 底栏 `Expanded` 内均可能触发 |
| **根因** | `Row(mainAxisSize: min)` + 固定 `horizontal: 24` padding；父级约束仅 ~48–130pt 宽 |
| **修复** | label 外包 **`FittedBox(fit: BoxFit.scaleDown)`** + **`Flexible` + `TextOverflow.ellipsis`**；勿仅缩 padding |
| **案例** | Runioy `fapon_helm_pill_button.dart`（2026-07-01，Phase 7 17 fail → 0 fail） |

## KeyboardVeil 内再套 ListView

| 项 | 说明 |
|----|------|
| **现象** | `Vertical viewport was given unbounded height` |
| **根因** | `FaponVelmKeyboardVeil` 默认包 **`SingleChildScrollView`**，child 再为 **`ListView`** → 双 scroll + 无界高 |
| **修复** | KeyboardVeil 内改 **`Column`**（或 `faponScrollable: false` + 单层 ListView）；单层 scroll 即可 |
| **案例** | Runioy `fapon_velm_remix_workshop_layer.dart`（2026-07-01） |

## Bottom sheet 固定高 Column 小屏溢出

| 项 | 说明 |
|----|------|
| **现象** | Filter / Goal sheet 底部 chip + 按钮区 overflow ~20–30px（375 高） |
| **根因** | `height: MediaQuery * 0.45~0.5` 内 **`Column` + `Spacer` + 多行 Wrap** 无滚动 |
| **修复** | 中间 chip 区 **`Expanded` + `SingleChildScrollView`**；底栏 Row 保留固定 |
| **案例** | Runioy `fapon_helm_filter_sheet_layer.dart`（2026-07-01） |

## Report concern 假请求 UX（录屏 / 演示）

| 项 | 说明 |
|----|------|
| **需求** | 举报页点击 Send 后 **勿调 mailto**；展示 loading → 假成功 → 自动返回上一页 |
| **流程** | 校验非空 → `barrierDismissible: false` 的 `AlertDialog` + `CircularProgressIndicator` → `Future.delayed(~1.2s)` → `if (!mounted) return` → 关 dialog → `Report sent` SnackBar → `Navigator.pop` |
| **防重入** | `_sending` 标志 + 按钮 `onPressed: null` |
| **文案** | 页脚去掉「opens in mail app」；成功文案统一 **Report sent** |
| **依赖** | 可移除该页 `url_launcher`；`reportEmail` 常量可保留供协议 MD 引用 |
| **案例** | Petloo `teqpe_report_laneqe.dart`（2026-07-01） |

## Yearly Recap frame 安全区（9:16 导出卡）

| 项 | 说明 |
|----|------|
| **现象 A** | 装饰 frame 内容侵入边框：标题 / milestone / mosaic 被 `teqpe_recap_frameqe` 裁切 |
| **修复 A** | **`_TeqpeRecapFrameLayoutqe`**：letterbox `7/18` + inner 横向 16%、上 22%、下 20%；`Positioned` 锁安全区；文案 title/moments/top pet **各 1 行**；milestone **Wrap + ClipRect ≤2 行**；**有图时** mosaic 占安全区高 **≥54%**（无图不占 mosaic 高，见 §Yearly Recap mosaic 槽位数量） |
| **现象 B** | 预览区裁切 / 双重缩放 |
| **修复 B** | `LayoutBuilder` 算 scale → **`Transform.scale`** 包 `RepaintBoundary`（阴影在 boundary 外）；导出 logical **320×568** 不变 |
| **勿** | 安全区内 `Column+Spacer` 撑破 `Positioned` 高度；`FittedBox` 再套已 scale 的 `SizedBox` 双重缩放 |
| **案例** | Petloo `teqpe_export_renderqe.dart` / `teqpe_recap_previewqe.dart`（2026-07-01） |

## Yearly Recap mosaic 槽位数量（最多 2 张 · 无图不占位）

| 项 | 说明 |
|----|------|
| **现象** | 产品要求 recap **最多 2 图**；Simulator 看似正常，**真机**出现 **4 个图片槽**（2×2）；**0 张图**时仍至少 **4 个空 placeholder** |
| **根因** | ① `_mosaicFilesqe` **`take(4)` + while 补 `null` 至 4 项** ② `GridView.count(crossAxisCount: 2)` **固定循环 4 cell** ③ `minMosaicShareOfContentqe` 无图仍占安全区 **54%** |
| **误判** | Simulator 预览 scale 后只露出第一行 2 格 → 误以为「已是 2 槽」 |
| **修复** | 常量 **`teqpeRecapMaxMosaicSlotsqe = 2`**；返回 **`List<File>`**（只含真实文件，**勿 null padding**）；`mosaicSlotCount==0` → **`minMosaicHeight=0` + 不渲染 mosaic Row**；1～2 张用 **`Row` + `Expanded` + `AspectRatio(1)`**，勿 2×2 GridView |
| **去重** | 仍用 **`Set<String> seenPathsqe`**（相对路径）；先 pin 后当年 moment（与 moment 数无关） |
| **案例** | Petloo `teqpe_recap_previewqe.dart` · `teqpe_export_renderqe.dart`（2026-07-01 对话批次） |

## Provider Store 缺 `foundation.dart` → iOS 编译失败

| 项 | 说明 |
|----|------|
| **现象** | Xcode / `flutter run`：`Inferred type argument 'XxxGate' doesn't conform to the bound 'ChangeNotifier?' of 'ChangeNotifierProvider'`；同文件 **`extends_non_class`**、`notifyListeners isn't defined` |
| **根因** | Model 写 `extends ChangeNotifier` 但**未** `import 'package:flutter/foundation.dart';`（或 `material.dart`）；Dart 解析不到 Flutter 的 `ChangeNotifier`，Provider 泛型约束失败 |
| **修复** | Store 类文件补 **`import 'package:flutter/foundation.dart';`**（与同包其它 Store 一致，如 `TeqpeLaneStoreqe`） |
| **验收** | `flutter analyze lib/.../teqpe_app.dart lib/.../xxx_gate.dart` → 0 error |
| **案例** | Petloo `teqpe_wallet_gateqe.dart`（2026-07-01） |

## Yearly Recap mosaic 去重（path 级 · 已并入上条槽位逻辑）

| 项 | 说明 |
|----|------|
| **现象** | 2×2 前两格同图；`Moments logged: 2` 但仅 1 张不重复附件 |
| **根因** | collage pin 循环 **无 path 去重**；多 moment 共用 `photoRelativePathqe` |
| **修复** | 统一 `tryAddPhotoqe` + **`Set<String> seenPathsqe`**；先 pin 后当年 moment；**最多 2 张 unique**（见上条，勿再 pad 至 4） |
| **产品语义** | moment 数 ≠ 图数；recap 展示 **不重复照片** |
| **案例** | Petloo `teqpe_recap_previewqe.dart` `_mosaicFilesqe`（2026-07-01） |

## Tally sheet / 模态列表无空态

| 项 | 说明 |
|----|------|
| **现象** | Bottom sheet / 弹窗 `ListView` 数据源为空时 **整页空白**（仅标题栏） |
| **修复** | 与全页空态一致：条件分支 → **`TeqpeEmptyZenqe`**（icon/插画 + copy + CTA）；弹窗内 CTA 可 **pop + push** 目标页 |
| **案例** | Petloo `TeqpeTallySheetqe`：`activePetsqe.isEmpty` → No tallies yet + Manage pets（2026-07-01） |

## Add Pin / 内容型 Bottom Sheet 动态高度

| 项 | 说明 |
|----|------|
| **现象** | `showModalBottomSheet` 默认半屏 + 裸 `ListView`：条目少时 **大片空白**；无 drag handle / 标题 |
| **修复** | `isScrollControlled: true` + `backgroundColor: transparent` + **`DraggableScrollableSheet`**；`initialChildSize = (header + n×rowH) / screenH` **clamp 0.32–0.72**；顶 **40×4 handle** + title + Close；列表 **卡片行** + `ListView.separated` 绑 `scrollController` |
| **已选态** | 已 pin 项 **opacity + Already pinned**，`onTap: null` |
| **案例** | Petloo `TeqpeAddPinSheetqe.showqe`（2026-07-01） |

## Collage Pinboard 全格展示

| 项 | 说明 |
|----|------|
| **现象** | `itemCount: pins.length` 仅 1  pin 时 **单格贴角**，pinboard 不像 mood board |
| **修复** | `itemCount: slotCount()`（6 或 9）；已填 pin + **空槽 ghost**（描边 + `push_pin_outlined`，tap → add）；画布 **`empty_collage` 低 opacity 底纹** + 渐变 surface + 阴影 |
| **导出** | `RepaintBoundary` 包画布与预览一致（含空槽） |
| **案例** | Petloo `teqpe_collage_boardqe.dart` `_pinboardCanvasqe`（2026-07-01） |

## Petloo Tab Shell 底栏（3 Tab · underline 非 pill）

| 项 | 说明 |
|----|------|
| **规范** | 视觉蓝图：**primary 图标 + 2px 下划线**，unselected `secondary` 60%；**禁止 pill**（与 Runioy 等不同） |
| **实现** | **`TeqpeTabRailqe`**：`enum TeqpeTabSlotqe`；左右 margin 12；`AnimatedPositioned` 32×2 指示条；`InkWell` + `AnimatedScale` |
| **文件** | `teqpe_shell/teqpe_tab_railqe.dart` |
| **案例** | Petloo（2026-07-01） |

## Petloo 全屏半透明 Shell 背景（Welcome + Tab）

| 项 | 说明 |
|----|------|
| **现象** | Welcome / Milestone / Lane 空态「太白太简约」，仅 `grainShell` @ 6% 几乎不可见 |
| **模式** | Stack 自下而上：① `ColoredBox(surface)` ② **`splashFrost` `BoxFit.cover`** @ light **0.52** / dark **0.38** ③ **surface 渐变 scrim**（light **0.38→0.31**）④ grain @ 6% ⑤ corner blob |
| **Welcome** | 独立 Scaffold Stack（不经 Tab Shell）；内容与 Boot Lane 同 asset `teqpe_splash_frostqe.png` |
| **Tab 三页** | 改 **`TeqpeShellStackqe`** 一次生效；`TeqpeTabShellqe` = `TeqpeGlobalBackground` → ShellStack → transparent Scaffold |
| **勿** | 各 Tab 子页再叠一层全屏背景（违反 GlobalBackground 只包 Shell 一次） |
| **案例** | Petloo `teqpe_welcome_gateqe.dart` · `teqpe_shell_stackqe.dart`（2026-07-01 对话批次） |

## Premium 空态插画覆盖清单（Petloo · app-wide）

| 项 | 说明 |
|----|------|
| **机制** | `premiumArtUnlockedqe` → `teqpeEmptyIllustrationForqe(slot, true)` → `TeqpeEmptyZenqe.illustrationPathqe` @ **opacity 0.3** |
| **slot 表** | `board`→empty_board · `lane`→empty_lane · `collage`→empty_collage · 其它→empty_state_mark |
| **已接 TeqpeEmptyZenqe** | Milestone 全页空 · Lane 全页空 · Collage · Tally sheet · Milestone Recent · Lane 筛选空（2026-07-01 补） |
| **自定义空态须手动接** | **Manage pets** `_emptyBannerqe` 不经过 `TeqpeEmptyZenqe` → 易漏 premium；改法：读 wallet + 同 illustration 分支 |
| **unlock 链** | 未解锁时 `showUnlockLinkqe` + `onUnlockqe` → `TeqpePremiumArtqe`（50 coins） |
| **grep 验收** | `rg TeqpeEmptyZenqe\|_emptyBanner\|No pets\|Nothing matches` 逐页核对 `illustrationPathqe` / 自定义 banner |
| **案例** | Petloo `teqpe_manage_petsqe.dart` · `teqpe_lane_scrollqe.dart` · `teqpe_milestone_boardqe.dart`（2026-07-01） |

## 重构 import 误删 Legal WebView（Petloo Welcome）

| 项 | 说明 |
|----|------|
| **现象** | Welcome 改背景后 iOS 编译失败：`TeqpeLegalWebqe isn't defined` |
| **根因** | 清理「未使用 import」时删掉 **`teqpe_dialog_gateqe.dart`**，但 **`TeqpeLegalWebqe` 定义在该文件**（非 `teqpe_legal_urlsqe.dart`） |
| **修复** | 恢复 `import 'teqpe_dialog_gateqe.dart';`；改 Welcome 背景时保留 legal / dialog 相关 import |
| **验收** | `flutter analyze teqpe_welcome_gateqe.dart`；真机点 Terms + Privacy |
| **案例** | Petloo `teqpe_welcome_gateqe.dart`（2026-07-01） |

## 关联

- Dialog TextField 退场：`02_audit_risk/a面研发checklist/06-Flutter对话框输入框/SKILL.md`
- 批次错题本：`cursor-ios-batch/docs/Flutter常见陷阱.md`
