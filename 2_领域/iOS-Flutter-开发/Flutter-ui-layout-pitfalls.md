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

## 空态 CTA 勿用 asymmetric padding 避让 FAB

| 项 | 说明 |
|----|------|
| **现象** | 空态 icon/文案居中，主按钮（Create Folder 等）**左偏**，右留白明显更大 |
| **根因** | 为避开 shell 右下角 FAB，给 CTA 包 **`EdgeInsets.only(right: N)`**（如 `iksReserveTrailingKp: 72`）；仅缩右侧，cross 轴视觉中心偏移 |
| **修复** | 去掉单侧 padding；空态 Column 用 **`crossAxisAlignment: CrossAxisAlignment.center`**；CTA 保持对称全宽。FAB 避让改 **scroll bottom padding** 或减少重复入口，勿牺牲水平居中 |
| **适用** | 共享空态 widget + Tab Shell FAB 并存（Skinoo Glowplan 等） |
| **案例** | Skinoo `IkbsyEmptyIksZenby` / `ikbsy_glowplan_iks_home_kp.dart`（2026-07-03） |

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

> **高频、易误判、曾反复踩坑**（Knitio Stitch Loop 2026-06-30；Runioy Tab Shell 2026-07-02；同类 PageView / IndexedStack + 自定义 segment bar 架构至少出现 **4** 次）。

| 项 | 说明 |
|----|------|
| **现象** | FAB 悬在屏幕中下部，与底部导航栏之间有大段空白（约一张卡片高）；或 FAB **底边贴住 / 略压** bottom nav 顶边；`Positioned(bottom: 16)` / `Padding(bottom: 72)` 已写仍无效；背景纹理铺满全屏，误以为「容器已经到底」 |
| **误判** | ① 以为列表 `padding-bottom: 100` 是主因；② 以为 `MediaQuery.removePadding` / 去掉 SafeArea 即可；③ 在 **PageView 子页 Scaffold** 里用 `Stack + Positioned` 或自定义 `FloatingActionButtonLocation` 微调 inset |
| **根因（层级）** | FAB 与底部导航 **不在同一 Scaffold 布局系统**：<br>`Column → Expanded → Stack → Positioned(FAB)` 与 `Column → SafeArea(segmentBar)` 是兄弟节点。Flutter **不会**自动把前者 FAB 贴到后者导航上方。<br>外层 `Stack` 背景（grain/纹理）**全屏铺底**，透明 Tab 页透出背景，造成「内容区已到底」的假象；实际 FAB 的参考系可能是 **PageView 子页/内容高度**，而非 segment bar 顶边。 |
| **伴随现象** | 列表条目少时，文档流在 FAB 附近「结束」，下方仍是可滚动/可透视的空白——这是 **短内容 + 满高 viewport** 的正常留白，与 FAB–导航间距问题是两回事。 |
| **错误修法（无效或反复）** | Tab 内 `Scaffold.floatingActionButton`；`Expanded` 内 `Stack` + `Positioned(bottom: N)`；子页 FAB 外包 `Padding(bottom: 72)` 硬猜 nav 高度；仅改 `FloatingActionButtonLocation.getOffset`；只减列表 bottom padding |
| **正确修法** | **Shell 层单一 `Scaffold`**，三件套同屏：<br>`body: PageView(...)`<br>`bottomNavigationBar: segmentBar`（或 `NavigationBar`）<br>`floatingActionButton: 条件 FAB`<br>`floatingActionButtonLocation: FloatingActionButtonLocation.endFloat`（默认）<br>Flutter `_ScaffoldLayout` 会把 FAB **自动抬到 bottomNavigationBar 之上**（标准 margin ~16）。 |
| **结构示意** | ✅ `Scaffold(body, bottomNavigationBar, floatingActionButton)`<br>❌ `Column(Expanded(Stack(PageView, Positioned FAB)), segmentBar)` |
| **排查清单** | 1. FAB 与 nav 是否同一个 `Scaffold`？<br>2. FAB 是否仍在 `PageView` 某一子页内？<br>3. 是否有多层 `Scaffold` 嵌套导致 body 高度被压缩？<br>4. 空白是 **FAB↔nav** 还是 **最后一条列表↔FAB**？（后者短列表正常，加 `SliverFillRemaining` 仅影响滚动观感）<br>5. 改 Shell 结构后须 **Hot Restart**，非 Hot Reload |
| **适用** | Story / PageView / **IndexedStack** + 自定义底部 segment bar + Tab 级 FAB（Knitio `YsMainShellLk`、Runioy `FaponVelmTabShellLayer`、同类工具包 Tab 架构） |
| **案例** | `Knitio-Flutter` `ys_main_shell_lk.dart`：`Observer → Scaffold(body: PageView, bottomNavigationBar: _YsStorySegmentBarLk, floatingActionButton: YsStitchAddPatternFabLk)`<br>`Runioy-Flutter` `fapon_velm_tab_shell_layer.dart`：`Stack(grain) → Scaffold(body: IndexedStack, bottomNavigationBar, floatingActionButton: 按 tabIndex 条件 FAB)`；子页 `FaponHelmForgeLaneLayer` / `FaponVelmAlbumHomeLayer` **只保留 body**，删内层 `floatingActionButton` + `bottom: 72` |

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

## 全屏图 scrim 勿用 dark 模式 onSurface（洗白而非压暗）

| 项 | 说明 |
|----|------|
| **现象** | 系统暗黑时 Splash / Welcome 仍像浅色；用户认为 App「没有深色模式」 |
| **根因** | 遮罩写 `colorScheme.onSurface.withOpacity(...)`；**dark 主题下 onSurface 是浅色字**（如 `#EDE8E5`），叠在浅色 PNG 上会洗白 |
| **修复** | 抽 **`uyImageScrimPj` / `uyHeroScrimGradientPj`**：light 用 `onSurface`（深字色压暗）；dark 用 **`surface` 或 `Colors.black`** 压暗；`MaterialApp` 引导态也须 `darkTheme + themeMode.system` |
| **案例** | Inkloo `uy_inkloo_theme_pj.dart` · `uy_splash_view_pj.dart` · `uy_welcome_view_pj.dart`（2026-07-02） |

## Inkloo dark 隐藏 shell corner blob（dusty rose · 87-0702）

| 项 | 说明 |
|----|------|
| **现象** | 系统暗黑时主 Tab / Sheet Detail 右上、左下仍见 rose blob，与 `#1A1716` surface 冲突 |
| **根因** | `UyShellBackgroundPj` 仅调低 blob opacity，未区分 light/dark |
| **修复** | **`if (!uyIsDarkPj)`** 才渲染 shell 两角 blob；Coin Store **页级**右上 blob 同步隐藏；**Promo 大卡内** blob 可保留（卡片装饰） |
| **保留** | surface `ColoredBox` + paper grain @ 7%（dark 仍可见 faint 纹理） |
| **勿** | dark 下用更低 opacity 凑合；勿删 Promo 卡内 blob 除非产品明确要求 |
| **案例** | Inkloo `uy_ui_helpers_pj.dart` · `uy_coin_store_view_pj.dart`（2026-07-02 对话续） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-深色模式修复.md` §② |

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
| **案例** | Treloo `vn_look_detail_ar.dart`（2026-07-01）；Wardio `wrdui_composeui_look_layer.dart` Compose Look **Add Mirror Photo**（2026-07-03） |

## Coin Store Regular 网格行距过大 + Promo 左条溢出

| 项 | 说明 |
|----|------|
| **现象** | Regular 两行卡片间空白巨大；Promo 左侧 primary 竖条延伸到 footer 下方 |
| **根因** | `SliverGridDelegateWithFixedCrossAxisCount` **`childAspectRatio` 过小**（如 0.92）→ 单元格高于内容；Promo `SizedBox(height:196)` 固定高但内容 Column `mainAxisSize.min`，左条 `Positioned bottom:0` 仍撑满 Stack |
| **修复** | Regular **`childAspectRatio` ≈1.15–1.2**；Promo 降车道高（如 **168**）+ 卡片背景 **`height: double.infinity`** |
| **案例** | Bakioo `kaibu_coin_kab_store.dart` `_KabStoreVisuals`（2026-07-03） |

## Coin Store Regular 网格小屏纵向溢出（固定 mainAxisExtent）

| 项 | 说明 |
|----|------|
| **现象** | 320pt 下 `_KabRegularCardiu` Column **`overflowed by ~27px on the bottom`**；约束约 `w=101, h=95.8` |
| **根因** | `childAspectRatio: 1.18` 格高不足；卡内 icon + 双行 coins + Buy pill 总高 > 内容区；`KaibuSlantKabCardiu` 左条 14px 再占宽 |
| **修复** | 改 **`mainAxisExtent: 148`**；卡内单行 `N coins` + **`Spacer`** + **`kabCompact` Buy pill**（`vertical: 6`）；Promo 卡底栏同样 `Spacer` |
| **测试** | 直 pump `KaibuCoinKabStoreLayeriu`；`tester.takeException() isNull` @ 320/375/390 |
| **勿** | 只缩价签 `FittedBox` 不增格高 |
| **案例** | Bakioo `kaibu_coin_kab_store.dart`（2026-07-03 hukess） |

## Coin Store 促销行 ListTile overflow

| 项 | 说明 |
|----|------|
| **现象** | IAP 页 promo 行 `RenderFlex overflowed`（trailing 文案 + 按钮挤在一行） |
| **根因** | `ListTile.trailing` 内 **Row 无 Flexible**，窄屏 trailing max width 受限 |
| **修复** | 改 **`Padding` + `Row`**：`Expanded/Flexible` 包文案，`TextOverflow.ellipsis`；按钮 `mainAxisSize: min` |
| **案例** | Braoio `bepy_coin_epy_store.dart` promo 行（2026-07-01） |

## Braoio Coin Store 主题化重构（87-0701 · moss+cream 厨房账本）

| 项 | 说明 |
|----|------|
| **需求** | 内购页勿通用商城 ListTile/纯网格；贴合 **Simmer & Gather**「储藏室 / 市集票券」叙事 |
| **视觉锁** | moss+cream · **full-bleed section band**（同 Daily Prompt）· `IconEpyContainer` · Roboto Slab 分区标题 |
| **余额卡** | 与 Profile 对齐 **Kitchen Wallet**：渐变 + `soup_kitchen` 水印 + 免费导出 pill + **`AnimatedSwitcher`** + 刷新（支付中 disabled） |
| **Regular** | 全幅 **`primaryContainer` band** + 副标题「Pantry staples…」；**Pantry Jar** 2 列卡：档位名（Pinch pack / Simmer starter / Weeknight stock…）+ 主题 icon（egg / ramen / soup_kitchen…）+ 圆角 **Simmer price pill**；1089 档 **Top pick** 角标 |
| **Limited Promo** | 全幅 **warning tint band**；横向 **Market Ticket**（左撕边条 + 角标 **Simmer Deal / Chef's Pick** + 原价删除线）；与 Regular **布局形态不同**（合规：两专区勿同型竖列表） |
| **壳** | **`ShellEpyBackground`** + **`SingleChildScrollView`** + **`GridView.count(shrinkWrap)`**（eager 构建，见 widget test 条） |
| **易错** | `Row` 内 `CustomPaint(size: double.infinity)` → 票券高度异常；网格 coin 数用 **`FittedBox(scaleDown)`**；角标 **`Stack(clipBehavior: Clip.none)`** |
| **勿** | 只抄 Petloo/Treloo 冰蓝网格不改文案/icon；`CustomScrollView` + lazy sliver 却不改 test scroll |
| **案例** | Braoio `bepy_coin_epy_store.dart`（2026-07-01 对话批次） |

## Braoio Drawer 侧栏精修（87-0701 · top tabs + drawer）

| 项 | 说明 |
|----|------|
| **现象** | 视觉蓝图要求 drawer 含 wordmark + 余额 + 次级路由，但实现为 **原生 `DrawerHeader` + 裸 `ListTile`**，与 Profile / Welcome 脱节 |
| **模式** | **Drawer 视觉跟 Profile 页对齐**，而非独立一套 Material 清单 |
| **Drawer 壳** | `Drawer(shape: RoundedRectangleBorder` 仅 **topRight/bottomRight 24**`)` · `elevation: 8` · 内容 `SingleChildScrollView` + 底栏版本号 |
| **Header** | 自定义 `Container` 渐变 band（非 `DrawerHeader`）；**`Stack(clipBehavior: Clip.hardEdge)`** + `CornerEpyBlob`；52×52 品牌 icon + 字标 + **Beginner Kitchen** chip |
| **余额** | 紧凑 **Kitchen Wallet** 渐变卡（同 Profile `_WalletEpyHeroCard`）；MobX 余额须 **`Observer`** 包在 drawer 内 |
| **菜单** | 分区标题 **Quick Actions / Legal & Support**；圆角 icon 槽 + 副标题 + chevron；`DecoratedBox` 卡片组 + `indent` divider |
| **导航** | 统一 helper：`Navigator.pop` → `pushNamed`，避免每项重复两行 |
| **勿** | 侧栏仍用 ListTile 无副标题；Header Stack 不设 clip 导致 blob overflow；余额直接读 store 不用 Observer |
| **适用** | 视觉锁为 **top tabs + drawer** 的工具包（Braoio 等）；Profile 已有一套 wallet/menu 时优先 **镜像缩版** 而非另起炉灶 |
| **案例** | Braoio `bepy_tab_epy_shell.dart` `_DrawerEpyPanel`（2026-07-01 对话批次） |

## Braoio Step Shot 附件页精修（87-0701 · Gallery/Camera 选择流）

| 项 | 说明 |
|----|------|
| **现象** | `/tutorial/:id/step-shot` 仅居中两个 **96×96** 小方块，大片留白、层次弱，与 Report / Coin Store 精修脱节 |
| **模式** | 跟 **Report concern** 同一套 push 子页 polish：**`ShellEpyBackground` + `Stack(clipBehavior: Clip.hardEdge)` + `CornerEpyBlob`** |
| **说明卡** | 渐变 `primaryContainer→surfaceVariant` band + 52×52 **`Icons.add_a_photo_outlined`** 白底 icon 卡 + 标题 + 正文；正文可插 **`sessionEpyNode.findTutorialByIdepy` 教程名** |
| **选择入口** | Gallery / Camera 改 **并排 Expanded 卡片**（高 **148**）：56×56 `primaryContainer` icon 槽 + **titleSmall** + **labelSmall 副标题** + outline 边框 + 轻 shadow；**勿**再裸 96×96 方块居中 |
| **图标** | 视觉蓝图与 widget test 仍认 **`Icons.photo_library` / `Icons.photo_camera`**（filled）；美化勿改 outlined 除非同步改 test |
| **预览态** | `ConstrainedBox(maxHeight: screen×0.5)` + **`surfaceContainerHighest`** 圆角 12 + `BoxFit.contain`；底栏固定：**`GradientEpyButton` Attach** + **Choose another photo** 次操作 |
| **隐私** | 底部 **`Icons.lock_outline` + labelSmall**「Photos stay on your device — never uploaded.» |
| **勿** | 预览裸 `Image.file` 无底色（见 §附件截图 pillarbox）；picker 态用 `Expanded+Row` 居中两个小 tile |
| **验证** | `flutter test test/pages/step_screenshot_attach_flow_test.dart` pass |
| **案例** | Braoio `bepy_step_epy_shot.dart` → `_PickerEpyPanel` / `_PickerTileEpy`（2026-07-01 对话批次） |

**复用原则**：Simmer Atlas 工具链二级页（Prep Note / Step Shot）优先 **Shell 背景 + 说明卡 + 底部固定 CTA**；**Voice Note** 为录音专用页，用 **居中录音台** 范式（见下节），底栏 Save/Discard 仍固定。

## Braoio Voice Prep Note 录音页精修（87-0701 · 居中录音台）

| 项 | 说明 |
|----|------|
| **现象** | Voice Prep Note 控件堆左上角、大片留白；方麦 + 圆环错位；播放条假进度 |
| **布局** | **`Expanded` + `mainAxisAlignment: center`** 居中录音区；底栏 **Save 渐变 + Discard**；空闲态底部 hint 文案 |
| **状态 chip** | `_VoiceStatusChipEpy`：录音中 danger 浅底 + 红点；录完 **Review your note** |
| **计时** | `displayLarge` + **`FontFeature.tabularFigures()`** + 宽 letterSpacing |
| **波形** | `_VoiceWaveformStripEpy`：18 竖条；录音中 `AnimationController` + `sin` 动画；空闲/录完静态占位 |
| **录音钮** | `_VoiceRecordButtonEpy`：**圆形 80×80** danger；录音中 **stop + 双层脉冲环**（弃方麦叠圆环） |
| **播放** | `_VoicePlaybackCardEpy`：play/pause 槽 + **`LinearProgressIndicator`** + 当前/总时长；**`onPositionChanged` / `onDurationChanged`** 真进度 |
| **Discard** | **`_playerepy.stop()`** 再重置路径/状态；重录前同样 stop player |
| **勿** | 硬套 Step Shot 的 Gallery/Camera 双卡；播放进度用固定 0.5 假值 |
| **验证** | `flutter test test/pages/voice_prep_note_recorder_test.dart` pass |
| **案例** | Braoio `bepy_voice_epy_note.dart`（2026-07-01 对话批次） |

## Braoio Gather Filter 筛选页精修（87-0701 · push 子页）

| 项 | 说明 |
|----|------|
| **现象** | Filter Saved Recipes 仅裸 `FilterChip` + `Spacer`，大片空白，与 Report / Drawer 视觉脱节 |
| **壳** | **`ShellEpyBackground` + `CornerEpyBlob`**（`Stack(clipBehavior: Clip.hardEdge)`）；AppBar **close** 返回 |
| **说明卡** | `primaryContainer` band + tune icon + **Narrow your ledger** + 动态 `_summaryepy`（无筛选 / Matching X · Y） |
| **分区** | `_FilterEpySection`：Cuisine / Difficulty 各带 icon 标题 + **`Wrap`** 自定义 **`_FilterEpyChip`**（选中 primary 底 + onPrimary 字） |
| **底栏** | Report 风固定栏：圆角顶 + shadow；**Apply** `GradientEpyButton` + **Clear** `OutlinedButton`；hint 文案随 `_hasActiveFiltersepy` 切换 |
| **逻辑** | Clear → `clearFiltersepy` + pop；Apply → `setFiltersepy` + pop；chip 再点取消选中 |
| **勿** | Column 内 `Spacer()` 撑空白；继续用 Material `FilterChip` 默认样式 |
| **验证** | `flutter test test/pages/cuisine_difficulty_filter_panel_test.dart` pass |
| **案例** | Braoio `bepy_gather_epy_home.dart` `GatherFilterEpySheet`（2026-07-01 对话批次） |

## Braoio Saved Recipe Detail 用户内容优先（87-0701 · Gather 详情）

| 项 | 说明 |
|----|------|
| **现象** | 用户以为在教程详情加了笔记/图/音「不见了」；或 Gather 详情步骤图占满屏、用户内容被挤下面 |
| **展示位置** | **Tutorial Diagram Detail**（Atlas 点进）：只读 bundled 步骤图 + AppBar 四个 **录入** 按钮；**不渲染** prepNote / screenshots / voiceNotes |
| **查看位置** | **Gather Ledger → 点该食谱 → Saved Recipe Detail**（`bepy_gather_epy_detail.dart`） |
| **布局顺序** | ① Hero（缩略图 + 保存日期 + meta chip）② Prep Note ③ Step Screenshots **全宽中大图** ④ Voice Notes 播放卡 ⑤ Step Diagrams **末尾横向小缩略**（~108×132，省空间） |
| **壳** | `ShellEpyBackground` + `_GatherSectionHeaderEpy` / `_GatherSectionCardEpy` + 删除语音用 `showMossConfirmepyDialog` |
| **勿** | 在教程详情页期待看到用户 UGC；步骤图用全宽 contain 堆在笔记前面 |
| **验证** | `flutter test test/pages/saved_recipe_detail_test.dart` pass |
| **案例** | Braoio `bepy_gather_epy_detail.dart`（2026-07-01 对话批次） |

## MobX Observer + TabController 切换无效（87-0701 · Braoio）

| 项 | 说明 |
|----|------|
| **现象** | `TabBar` + 自定义 body（非 `TabBarView`）：点击 Tab **指示器动、内容不动** |
| **根因** | ① `TabController.index` 变化 **不会**自动 `setState` ② 外层 `Observer` 若 **未读取** `@observable tabIndex`，listener 里 `setTabIndex` **不会触发 rebuild** ③ 仅 listener 同步 store、build 仍绑 `_tabController.index` 时，rebuild 时机仍不可靠 |
| **修复** | ① **`build` 内显式读 `session*Node.tabIndex*`**（title / `IndexedStack` / `AnimatedSwitcher` key）② `TabBar.onTap: (i) { store.setTabIndex(i); controller.animateTo(i); }` — **设 `onTap` 后须手动 `animateTo`** ③ 可选 `initialIndex: store.tabIndex` |
| **勿** | 以为 `TabController.addListener` + 写 MobX 就够；Observer 内不读 observable |
| **测试** | `test/pages/main_tab_shell_test.dart`：点 Tab 文本 `.last` → 断言各 Tab 独有 copy（如 Tutorial Packs / Nothing gathered yet / Coin Store） |
| **案例** | Braoio `bepy_tab_epy_shell.dart`（2026-07-01 对话批次） |

## Braoio moss+cream 一级 Tab 页美化范式（87-0701）

> 视觉锁：moss+cream · Roboto Slab 标题 · `ShellEpyBackground` · `CornerEpyBlob` · `GradientEpyButton`

| 模式 | 实现要点 |
|------|----------|
| **Shell** | Tab 子页 Scaffold **`backgroundColor: transparent`**，背景由 Tab Shell 外层 `ShellEpyBackground` 一次铺好；一级页内可不再叠 grain |
| **Hero 卡** | 渐变 `primary→secondary` + 圆角 20–22 + 轻 shadow + 装饰 icon 水印（soup_kitchen / wallet） |
| **分组菜单** | `_SectionTitle` + `DecoratedBox` 圆角 18 卡片组；每行 42×42 `primaryContainer` icon 槽 + title + 13px 副标题 + chevron；组内 `Divider(indent: 68)` |
| **Kitchen Wallet** | Profile / Drawer / Coin Store **同一叙事**：余额大字 + `coins` 单位 + 免费导出 pill；MobX 余额区须 **`Observer`** |
| **列表卡** | Tutorial 等：`Padding` + `DecoratedBox(border+shadow)` + `ClipRRect` 包原 `ListTile` 行，项间 10px 间距 |
| **筛选 chip** | 弃裸 `FilterChip`；自定义胶囊 **icon + label** + outline，`SingleChildScrollView` 横滑防截断 |
| **禁用主按钮** | `GradientEpyButton`：`enabledepy=false` 时文字/图标 **`onSurface@45%`**，底 **`onSurface@12%`** — 勿 `onPrimary` 白字 |
| **小屏** | 钱包行用 `Text.rich` / `Flexible`；导出 pill 内文案 `ellipsis` |

| 页 | 文件 |
|----|------|
| Welcome | `bepy_welcome_epy_layer.dart` |
| Simmer Atlas | `bepy_atlas_epy_home.dart` |
| Profile | `bepy_profile_epy_layer.dart` |
| Gather Filter | `bepy_gather_epy_home.dart` `GatherFilterEpySheet` |
| 共享按钮 | `bepy_shared_epy_widgets.dart` `GradientEpyButton` |

| **案例** | Braoio 2026-07-01 对话批次（协议回填 + Tab 修复 + 三 Tab 美化 + Gather Filter + Drawer） |

## Braoio FAB.extended 前景色对比度不足（87-0701 · Gather Ledger）

| 项 | 说明 |
|----|------|
| **现象** | Tab2 **Compose Week Card** 扩展 FAB：深绿底 + 深绿字/图标，几乎不可读；视觉过重 |
| **根因** | `FloatingActionButton.extended` 仅设 `backgroundColor: primary`，M3 默认 **foreground 非 `onPrimary`** |
| **修复** | 抽 **`GradientFabEpyButton`**：`primary→secondary` 渐变 + **`onPrimary`** 字/图标；左侧 36 圆 **半透明白** icon 槽；双层 shadow；`floatingActionButtonLocation: endFloat` |
| **勿** | 只改 `foregroundColor` 仍显扁平；与 `GradientEpyButton` 风格分裂 |
| **文件** | `bepy_shared_epy_widgets.dart` · `bepy_gather_epy_home.dart` |
| **案例** | Braoio Gather Ledger FAB（2026-07-01 对话批次） |

## Braoio Meal Prep 选菜 / Premium Layout 二级页 polish（87-0701）

> 与 Gather Filter / Report 共用 **Shell + 说明卡 + 卡片列表 + 固定底栏** 范式；预览骨架用 **`MealLayoutPreviewEpy(compactepy: true)`**（见 `Flutter-widget-rasterize-export.md`）。

| 页 | 文件 | 要点 |
|----|------|------|
| **Compose Week Card** | `bepy_meal_epy_compose.dart` `MealComposeEpyLayer` | `ShellEpyBackground` + `CornerEpyBlob`；**Pick your week** 说明卡；`N of 7 selected` pill；弃 **`CheckboxListTile` 双指示器**（circle + checkbox）→ 缩略图行 + 单圆勾选 + 选中卡 primary 边框；底栏 **`_LayoutPreviewEpyStrip`**（layout 预览 + Premium layouts 链）+ **Continue** 渐变带箭头 |
| **Premium Layouts** | 同文件 `PremiumLayoutsEpyLayer` | 说明卡（Classic 免费 / Premium 25 coins）；**`_PremiumLayoutEpyTile`** 网格：`BepyImageBox` 铺满预览区；未选 premium **锁角标** / 选中 **check**；**Free** pill vs **warning 色 coins**；底栏选中名 hint + **Use Layout** 渐变 |
| **共享** | `GradientEpyButton` · `GradientFabEpyButton` | 禁用态见 §Braoio moss+cream 一级 Tab 页美化范式 |

| 易错 | 说明 |
|------|------|
| 列表双选框 | `CheckboxListTile` + `secondary` 圆 icon 冗余 clutter |
| 布局预览缩略 | `ThumbnailEpyFrame` 固定 72×72 不适 grid → picker/preview 用 **`MealLayoutPreviewEpy`** 或 **`BepyImageBox` + `BoxFit.cover`** |
| 底栏 | 勿裸 `Padding` + 按钮贴底；用 **圆角顶 `DecoratedBox` + SafeArea**（同 Filter） |

| **验证** | `weekly_meal_prep_card_composer_test.dart` · `premium_layout_picker_test.dart` pass |
| **案例** | Braoio `/meal-prep/compose` · `/meal-prep/layouts`（2026-07-01 对话批次） |

## Braoio Moss 风格确认弹窗（87-0701 · 替换 AlertDialog TextButton）

| 项 | 说明 |
|----|------|
| **现象** | Premium 解锁 / 金币不足：**原生 `AlertDialog` + 右下 TextButton**，层次弱、主 CTA 不明显 |
| **模式** | **`_MossEpyDialogShell`**：`Dialog` 24px 圆角 · `barrierColor: black@45%` · 顶 **60 圆 icon 槽**（`primaryContainer`）· 居中 title/body · **全宽 `GradientEpyButton` 主操作** + **`OutlinedButton` 次操作** |
| **API** | `showMossConfirmepyDialog`（bool?）· `showMossCoinShortageepyDialog(onGoToStoreepy:)` · `showMossAlertepyDialog`；`showPermissionepyDialog` 已改走 alert 壳 |
| **金币不足** | icon **`monetization_on_rounded`** + **`VisualEpyTheme.warningepy`**；主按钮 **Go to Store** + `storefront_rounded`；pop 后再 `pushNamed(store)` |
| **Premium 确认** | icon **`lock_open_rounded`**；Confirm / Cancel |
| **导出页** | `bepy_meal_epy_preview.dart` `_gateBasicExportepy` / `_gatePremiumExportepy` 同步替换 |
| **勿** | 无 TextField 的 coin gate 仍用 Material `AlertDialog`；主/次按钮同为 TextButton |
| **与 #06 关系** | 本模式 **无 TextField**，不适用 `hkpemPopDialog`；有输入框弹窗仍走 checklist #06 |
| **文件** | `bepy_shared_epy_widgets.dart` · `bepy_meal_epy_compose.dart` · `bepy_meal_epy_preview.dart` |
| **案例** | Braoio Not enough coins / Premium layout 对话框（2026-07-01 对话批次） |

## 装饰 blob Stack 溢出屏幕

| 项 | 说明 |
|----|------|
| **现象** | Welcome / Atlas 页测试或真机边缘出现 **黄色 overflow 条**；`CornerEpyBlob` 画在 Stack 外 |
| **根因** | `Stack` 默认 **`clipBehavior: Clip.hardEdge` 未设** 或子组件 translate 超出 |
| **修复** | 含装饰 blob 的 **`Stack(clipBehavior: Clip.hardEdge)`** |
| **案例** | Braoio welcome / atlas / search / **drawer header**（2026-07-01） |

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
| **案例** | Petloo `teqpe_export_renderqe.dart` `teqpeComparePreviewqe`（2026-07-01 对话批次）；**Wardio** `WrduiFlowuiPanel` accent-left 内嵌 `GridView.count(shrinkWrap)` → PulseGrid hot restart 红屏（2026-07-03）→ 改 Stack 左条 |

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

## Runioy Coin Store 横滑 Regular pill 纵向 overflow

| 项 | 说明 |
|----|------|
| **现象** | `Column` in `_FaponProductPill` **`overflowed by ~2px on the bottom`**；约束约 `w=102, h=138`（外层 `SizedBox(height: 168)` − padding − border） |
| **根因** | 横滑 `ListView` **不给子项撑满 cross 轴高度**，但 Column 内容（40 icon + title + **`FaponHelmPillButton` ~48pt**）总高 > 可用内高 |
| **修复** | ① 外层 **`SizedBox(height: 176)`** + 每项 **`SizedBox(height: 176, child: pill)`** 让 `Spacer()` 有剩余空间 ② 卡 padding 14→12；coins 用 **`titleMedium`** ③ skeleton 同步固定高 |
| **勿** | 仅 +2px 列表高而不给子项 explicit height（Spacer 仍可能算错） |
| **案例** | Runioy `fapon_velm_coin_store_layer.dart`（2026-07-02 UI 精修） |

## Runioy ice-blue 二级页美化范式（87-0701 · Phase 精修续）

> 前缀 `fapon` · Bloc · Playfair + Source Sans 3 · pill 28 · doodle `CustomPaint`

| 模式 | 实现要点 |
|------|----------|
| **引导卡** | 渐变 `primaryContainer→surface` + 圆 icon 槽 + 标题/副标题 + 可选 count badge + 右上 doodle |
| **双入口卡** | Form Photo 等：**Row 两 Expanded，高 148**，圆 icon + label + subtitle |
| **Catalog 行** | 52 缩略图 + 右下角肌群 icon；展开 **`AnimatedRotation` chevron** + `AnimatedCrossFade` 子列表 |
| **详情** | Hero 渐变（**AppBar 保留 drill title，Hero 用 Saved drill + 肌群，勿重复 title**）+ 三列 stat pill + 分区 `_FaponDetailCard` |
| **Chip** | checkpoint `primary` / goal `faponSuccess` 描边 pill |
| **测试** | 保留 `textContaining('Muscle group:')` 等；标题 duplicate → `findsOneWidget` 失败 |

| 页 | 文件 |
|----|------|
| Coin Store | `fapon_velm_coin_store_layer.dart` |
| Muscle Catalog | `fapon_crest_muscle_catalog_layer.dart` |
| Form Photo | `fapon_drift_form_photo_layer.dart` |
| Saved Drill Detail | `fapon_drift_drill_detail_layer.dart` |
| Forge Lane Home | `fapon_helm_forge_lane_layer.dart` |
| Drill Album Home | `fapon_velm_album_home_layer.dart` |
| Remix Workshop | `fapon_velm_remix_workshop_layer.dart` |
| Weekly Summary Compose | `fapon_crest_summary_compose_layer.dart` |
| Summary Preview Card | `fapon_quell_summary_preview_layer.dart` |
| Weekly Goal Sheet | `fapon_drift_goal_sheet_layer.dart` |

| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-UI精修.md` |

## KeyboardVeil 内再套 ListView

| 项 | 说明 |
|----|------|
| **现象** | `Vertical viewport was given unbounded height` → **白屏** |
| **根因** | `FaponVelmKeyboardVeil` 默认包 **`SingleChildScrollView`**，child 再为 **`ListView`** → 双 scroll + 无界高 |
| **修复** | **`faponScrollable: false`** + 单层 **`ListView`**（补 `keyboardDismissBehavior: onDrag`）；或 KeyboardVeil 内改 **`Column`** 勿再套 ListView |
| **案例** | Runioy `fapon_velm_remix_workshop_layer.dart`（2026-07-02 对话续批） |

## Runioy 3:4 导出卡（Weekly Summary Preview）固定高分配

| 项 | 说明 |
|----|------|
| **现象** | 预览卡内 **出现滚动条**；session 列表被 footer goal 区 **裁切**；导出 PNG 缺内容 |
| **根因** | `AspectRatio(3/4)` 内 **`Expanded` + `ListView`**：ListView 在固定高内仍按内容 intrinsic 撑开 / 溢出 |
| **修复** | session 区改 **`LayoutBuilder` + `Column`**（**禁止**卡内 ListView/ScrollView） |
| **行高** | `rowH = (maxH - gaps) / count`，clamp **26–36**；`<32` 走 **compact**（减 padding、隐藏 icon） |
| **溢出** | 仍放不下时显示 **`+N more sessions`**，勿滚动 |
| **固定区** | header + 三 stat pill + divider + footer goal ring 用 **固定高度**；仅中间 session 区 `Expanded` |
| **导出** | 外层页面可用 `ListView` 包 `RepaintBoundary`；**卡内**必须无 scroll |
| **对齐** | `视觉蓝图.md` · Imagery：ice gradient + grain 7% + doodle；Premium 徽章 |
| **案例** | Runioy `fapon_quell_summary_preview_layer.dart` · `_FaponExportDrillList`（2026-07-02） |

## Runioy Bottom Sheet 对比度（Goal Sheet 等）

| 项 | 说明 |
|----|------|
| **现象** | 副标题、滑块刻度 1/14、hint 卡、Quick pick 未选、Cancel 按钮 **对比不足** |
| **根因** | 主题 `labelSmall` 默认 **secondary**；hint 用 **`primaryContainer` 浅底 + onSurface 0.78**；sheet 底 **渐变洗字** |
| **修复** | sheet 底改 **纯色 `surface`**；正文/hint 用 **`onSurface` / onSurface 0.78**；hint 卡 **`surfaceContainerHighest` + outline 0.42**；Cancel 用 Theme 把 **primary→onSurface** |
| **案例** | Runioy `fapon_drift_goal_sheet_layer.dart`（2026-07-02） |

## Bottom sheet 固定高 Column 小屏溢出

| 项 | 说明 |
|----|------|
| **现象** | Filter / Goal sheet 底部 chip + 按钮区 overflow ~20–30px（375 高） |
| **根因** | `height: MediaQuery * 0.45~0.5` 内 **`Column` + `Spacer` + 多行 Wrap** 无滚动 |
| **修复** | 中间 chip 区 **`Expanded` + `SingleChildScrollView`**；底栏 Row 保留固定 |
| **案例** | Runioy `fapon_helm_filter_sheet_layer.dart`（2026-07-01）· **Swaioo** `swuva_modal_uv_sheets.dart` Voice Recorder / Quick Fill（2026-07-06） |

## Report concern 假请求 UX（录屏 / 演示）

| 项 | 说明 |
|----|------|
| **需求** | 举报页 **无邮箱输入**；点击 Send/Submit 后 **勿调 mailto**；展示 loading → 假成功 |
| **范式 A（Dialog）** | 校验非空 → `barrierDismissible: false` 的 `AlertDialog` + `CircularProgressIndicator` → `Future.delayed(~1.2s)` → `if (!mounted) return` → 关 dialog → `Report sent` SnackBar → `Navigator.pop` |
| **范式 B（内联按钮 + auto pop）** | 按钮三态 Send / Sending…+spinner / Report Sent 绿渐变 → delay → **`Navigator.pop`**（无 SnackBar） |
| **范式 C（内联按钮 + 成功页）** | 按钮 `faponLoading` + `Future.delayed(~1.2s)` → **`setState` 切全页成功 Scaffold**（`Icons.check_circle_outline` + **Report sent** + OK pop）；**勿**再留邮箱字段 |
| **防重入** | `_sending` / `faponSubmitting` 标志 + 按钮 disabled |
| **文案** | 页脚去掉「opens in mail app」；改为「Reports are reviewed by our support team.»；成功文案统一 **Report sent** |
| **依赖** | 可移除该页 `url_launcher`；`reportEmail` 常量可保留供协议 MD 引用 |
| **案例** | Petloo `teqpe_report_laneqe.dart`（范式 A · 2026-07-01）· Braoio `bepy_report_epy_layer.dart`（范式 B）· **Runioy `fapon_drift_report_form_layer.dart` + `fapon_crest_report_gate.dart`（范式 C · 2026-07-02）** |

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

## Runioy Welcome / Boot 透明壳黑屏（87-0701 · MaterialApp 路由）

| 项 | 说明 |
|----|------|
| **现象** | Welcome 中间 `Spacer()` 区全黑、标题 `onSurface` 叠黑底几乎不可读；Splash 控制台 `Unable to load asset: fapon_quell_splash_veil.png` |
| **根因 ①** | `MaterialApp.onGenerateRoute` 直出 `FaponMerkWelcomeLayer` / push 子页，**未**包 `FaponGlobalBackground`；`Scaffold(transparent)` 透出路由默认黑底（同 #09 Tab 黑屏，非 Tab 场景） |
| **根因 ②** | `FaponVelmAssetLane` 含 4 条 **不在** `image_prompts.json` / 磁盘的路径（splash veil、export base/premium、root skin）；Phase10 仅验 manifest 6 张 |
| **根因 ③** | Welcome 未引用已有 `welcome_ger_hero_plane_yy.png`，中间留白像「黑屏」 |
| **修复** | ① `FaponCrestRouteMap.faponPageRoute(child, faponShowFrost: …)` 统一包装 **named + 全部 push**（home Tab Shell 除外，自有 `ColoredBox+grain` Stack）<br>② `FaponGlobalBackground`：surface → 可选 frost（Welcome）→ grain @ 7%<br>③ Welcome 居中 hero 圆角卡 + 底渐变 scrim<br>④ asset 常量改指向 manifest live 6 张（splash 复用 welcome hero；export 复用 grain/tab scene） |
| **检测** | `rg 'MaterialPageRoute' lib --glob '*.dart'` 除 home 外应全走 `faponPageRoute`；`rg 'fapon_quell_splash_veil\|fapon_export_card' lib assets image_prompts.json` 应为 0 或已对齐 |
| **验收** | `flutter test` 39/39；真机 Welcome / Splash / push 详情 / Coin Store 主体为 surface 色 |
| **文件** | `fapon_crest_route_map.dart` · `fapon_global_background.dart` · `fapon_merk_welcome_layer.dart` · `fapon_velm_asset_lane.dart` |
| **案例** | Runioy（2026-07-02 对话批次） |

## Runioy MaterialApp 路由级 GlobalBackground 包装（通用范式）

| 项 | 说明 |
|----|------|
| **适用** | 非 GetX、用 `onGenerateRoute` + 大量 `Navigator.push(MaterialPageRoute)` 的 Bloc/MVC 包 |
| **模式** | RouteMap 静态方法：<br>`static Route<void> faponPageRoute(Widget page, {bool faponShowFrost = false}) => MaterialPageRoute(builder: (_) => GlobalBackground(faponShowFrost: frost, child: page));`<br>named 路由除 **自含底色的 Shell** 外一律 `faponPageRoute`；push 点改 `Navigator.push(RouteMap.faponPageRoute(Child()))` |
| **勿** | 只在 Tab Shell 铺底色、Boot/Welcome/push 子页裸跳；Welcome 仅 `Spacer()` 无 hero |
| **案例** | Runioy `fapon_crest_route_map.dart`（2026-07-02） |

## Runioy initialRoute 栈：勿 popUntil(isFirst)（87-0701）

| 项 | 说明 |
|----|------|
| **现象** | Save 成功或 Tab 根页侧滑返回 → Splash 启动页冻结 |
| **根因** | `MaterialApp(initialRoute: '/splash')` 使 **`isFirst` = Splash**；`pushReplacementNamed` 未必清栈；pop 回 Splash 时自动跳转不再执行 |
| **修复** | Boot → Home：**`pushNamedAndRemoveUntil(..., (_) => false)`**<br>Home 根：**`PopScope(canPop: false)`**<br>流程结束回主页：同上或 **`popUntil(name == /home)`**，**禁止 `isFirst`**<br>Splash：**`activate` 兜底重路由** |
| **自检** | 搜 `popUntil` + `isFirst`；Forge Lane 侧滑是否仍回 Splash |
| **案例** | Runioy `fapon_quell_save_confirm_layer.dart` · `fapon_quell_splash_layer.dart` · `fapon_crest_route_map.dart`（2026-07-02） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-导航与Draft状态.md` |

## Bottom Tab pill：切换时取消激活项也有动画 / 水波纹（旧 per-item pill）

| 项 | 说明 |
|----|------|
| **现象** | 3 Tab 底栏用 **per-item `AnimatedContainer` pill**（`primaryContainer`）；点另一 Tab 或 **PageView 滑动**时，**刚被取消选中的项**也播放背景淡出；已选中项再点仍有 **InkWell 水波纹** |
| **根因** | 每个 tab 项统一包 **`AnimatedContainer(duration: 200ms)`**，`color` 从 `primaryContainer → transparent` 会 **双向插值**；`InkWell(onTap: …)` 未区分已选 / 未选 |
| **修复（旧方案）** | ① **`duration: uySelected ? 200ms : Duration.zero`** ② 已选中 **`onTap: null`** + 透明 splash |
| **更优（Inkloo 2026-07-02 UI 精修）** | 改 **浮動膠囊 + 单块 `AnimatedPositioned` 滑块**（见下节），从根上避免「每项各自 AnimatedContainer 双向 lerp」 |
| **案例** | Inkloo 初版 `_uyTabItemPj` per-item pill（2026-07-02 早批）→ 同日续跑改为 `_UyFloatingTabBarPj` |

---

## Inkloo 浮動膠囊底栏（dusty rose · PageView + Bloc）

| 项 | 说明 |
|----|------|
| **模式** | **`Padding(horizontal: uyHorizontalInset)`** + **`DecoratedBox` 阴影** + **`ClipRRect(sheetTopRadius 28)`** + 纸纹 **`paper_grain@5%`** + outline 边框 |
| **滑块** | **`LayoutBuilder`** 算 `tabWidth`；**`Stack`** 内 **`AnimatedPositioned`**（280ms `easeOutCubic`）铺 **primary pill**（左右 margin 6）；上层 **`Row` + Expanded** 放 tab 项 |
| **Tab 项** | 选中：**`onPrimary` 字/icon** + **`AnimatedScale(1)`**；未选：**`onSurfaceVariant`** + scale **0.96**；**保留 onTap**（可重复点当前 tab） |
| **SafeArea** | **`bottom: viewPadding.bottom + 8`**，勿贴死屏幕底 |
| **勿** | ① 全宽 `border-top` 扁条（与视觉锁 floating 导航脱节）② 每项独立 pill 背景 AnimatedContainer（见上节双向 lerp）③ 未选字用 `primary`（对比不足） |
| **测试** | AppBar 与子页同 label 时 **`find.text('Shelf').last`** tap 底栏 |
| **文件** | `uy_tab_shell_view_pj.dart` `_UyFloatingTabBarPj` / `_UyTabItemPj` |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-UI精修.md` |

---

## Inkloo 自定义 filter / style tag（对比度 · 弃 FilterChip）

| 项 | 说明 |
|----|------|
| **现象** | Shelf Filter / Script Style 用 M3 **`FilterChip` / `ChoiceChip`**：未选白底浅边、选中灰褐底深字，**对比不足** |
| **修复** | 自订 **`_uyFilterTagPj` / `_UyStyleTagPj`**：<br>未选 **`surfaceContainerHighest` + `onSurface@0.32` 边框 1.5 + onSurface 字 w600**<br>选中 **`primary` 底 + `onPrimary` + check 12px + 可选 primary shadow** |
| **动画** | **`AnimatedContainer` 180ms** 仅改 decoration，勿双向 lerp 整页 |
| **适用** | 同一视觉锁内所有 multi-select 筛选、书体切换 chip |
| **案例** | `uy_modals_pj.dart` Shelf Filter · `uy_script_tab_view_pj.dart` Script Style |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-UI精修.md` |

---

## Inkloo dusty-rose Bottom Sheet 美化范式（Stroke Log · 对齐 Shelf Filter）

> 前缀 `uyipj` · Bloc · dusty rose `#A8727A` · `UyInklooThemePj.uySheetTopRadiusPj = 28`

| 项 | 说明 |
|----|------|
| **现象** | Stroke Habit Log Sheet 仅裸 `Chip` + `IconButton.filled` + 单行 `TextField`，层次弱、与已精修的 Shelf Filter 脱节 |
| **模式** | **同一包内已精修 sheet 为模板**（Shelf Filter `_UyShelfFilterSheetPj`），勿另起一套 Material 默认样式 |
| **壳** | `showModalBottomSheet`：`isScrollControlled: true` · **`backgroundColor: surface`** · `useRootNavigator: true` · **`SafeArea(top: false)`** · padding = **`viewInsets.bottom + viewPadding.bottom`** · 内层 **`SingleChildScrollView`** |
| **顶栏** | 居中 **40×4 drag handle**（`outline@55%`）→ **40×40 `primaryContainer` icon 槽** + **`titleLarge` + 副标题 `bodyMedium` muted** + 右上 **`TextButton` Cancel**（保留文案，测试依赖 `find.text('Cancel')`） |
| **元信息卡** | `surfaceContainerHighest` + outline 边框；左 **script style pill**（`primaryContainer` 浅底 + primary 字）；右 **calendar icon + 日期** |
| **计数区** | 分区标题 + hint；内卡 **`primaryContainer→surfaceContainerHighest` 渐变** + primary 浅描边；**48×48 圆形 ± 钮**（primary 底 + shadow；0 时 minus **disabled 灰**）；数字 **`AnimatedSwitcher` + `ScaleTransition`** + 「strokes」caption |
| **备注** | 分区标题「Note」；`TextField` **`filled: true`** + `surfaceContainerHighest` + **`noteSticky` prefixIcon** + 圆角 12 + focused primary 2px 边框；`minLines:1` `maxLines:3` |
| **Save** | 全宽 **`FilledButton.icon`** · 高 **`uyButtonMinHeightPj` (48)** · **`uyPillRadiusPj` 圆角** · `floppyDisk` icon |
| **键盘** | 整 sheet 包 **`uyKeyboardDismissShellPj`**；Cancel / Save 前 **`uyDismissKeyboardPj`**（与 #06 bottom sheet TextField 同族，widget test 已验） |
| **勿** | ① 裸 `Chip` / 默认 `IconButton.filled` 无阴影 ② sheet 无 `backgroundColor` 导致半透明洗底 ③ 改 Cancel 为仅 xmark 却不改 test ④ Save/Cancel 直接 pop 不收键盘 |
| **测试** | `stroke_habit_log_sheet_test.dart` · `dialog_textfield_test.dart`（Cancel + 输入后关闭无红屏） |
| **案例** | Inkloo `uy_modals_pj.dart` `_UyHabitLogSheetPj` / `uyShowHabitLogSheetPj`（2026-07-02 对话批次） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md` |

**复用原则**：Inkloo 其余 bottom sheet 精修时优先 **handle + icon 标题行 + 卡片分区 + pill 主 CTA**，与 Shelf Filter / Stroke Log 对齐。**已落地**：Photo Attach · Voice Recorder（2026-07-02 对话续跑，见 `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-填表页Modal与录音回放.md`）。

---

## Script Tab 胶囊 Row overflow → 列表卡 + cacheExtent（375pt）

| 项 | 说明 |
|----|------|
| **现象 A** | Phase 7：`RenderFlex overflowed by ~30px` — 三枚 `ActionChip` 横排 |
| **修复 A（初版）** | 改 **`Wrap`** + Key |
| **现象 B（UI 精修后）** | Tab Shell 内 widget test **`Export Summary` Found 0**；Quick Action tap 偏到 modal |
| **根因 B** | **`CustomScrollView` viewport 懒构建**：屏外 sliver（Export 卡）未 mount；页面总高 > 一屏 |
| **修复 B** | ① Quick Actions 改 **单列表卡**（三行 `_UyQuickActionRowPj` + Divider）② **`CustomScrollView(cacheExtent: 1200)`** ③ 书体 tag 对齐 Filter 自订样式 |
| **案例** | Inkloo `uy_script_tab_view_pj.dart`（2026-07-02 对话批次） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-UI精修.md` · widget test §Tab 页 cacheExtent |

---

## Coin Store SKU 横滑（窄屏 · 旧方案）

| 项 | 说明 |
|----|------|
| **现象** | Coin Store 内购 SKU 卡片 Row 在 375pt 溢出 |
| **修复** | SKU 区外包 **`SingleChildScrollView(scrollDirection: Axis.horizontal)`** |
| **案例** | Inkloo 初版 `uy_coin_store_view_pj.dart`（2026-07-02 Phase 7）；**后续已改** §Inkloo Coin Store 双区差异化 |

## Inkloo Coin Store 双区差异化（dusty rose · 87-0702）

| 项 | 说明 |
|----|------|
| **合规** | Regular / Limited-Time Promo **两区独立**；**禁止两区同为普通竖向单列表** |
| **Regular** | **账本面板**：单圆角容器 + 行间 `Divider`；行内左色条 + 圆形 coin 图标 + 数量 + 右侧 **`FilledButton`（`primary` 底 + `onPrimary` 字 + w700）** |
| **Promo** | **横向展示大卡**（~268×248）：渐变底 + corner blob + `Limited · save N%` + 划线原价 + 白底 `Get deal` CTA；与 Regular **形态完全不同** |
| **对比度** | **勿** Regular 价钮用 `FilledButton.tonal`（灰褐底 + 深字，对比不足）；改实心 primary |
| **背景** | 页内 paper grain + corner blob；余额区全幅渐变 + coins 图标 |
| **进页 bug** | init/query 误 pop 路由 → 见 `Flutter-iap-storekit-pitfalls.md` §进页 init 误 pop |
| **文件** | `lib/uyipj_inkloo/uyipj_flux_path/uy_coin_store_view_pj.dart` |
| **测试** | Regular 首屏断言 `90 coins`；Promo 须 **`scrollUntilVisible('Limited-Time Promo')`**（账本过长 + sliver 懒构建） |
| **案例** | Inkloo 2026-07-02 对话批次（进页闪退修复 → 布局重构 → 按钮对比度） |

## IAP 网格卡 Spacer 导致中间大块空白

| 项 | 说明 |
|----|------|
| **现象** | 内购 Regular 区 2 列 Grid 卡片 icon/文案在上、购买钮在下，**中间大片空白** |
| **根因** | `GridView` 固定 `childAspectRatio` 偏矮（如 0.76）+ 卡片 `Column` 内 **`Spacer()`** 撑满剩余高度 |
| **修复** | ① **删 `Spacer`**，内容区 `mainAxisSize: min` + `Align(top)` ② 固定目标 cell 高（如 **118pt**）按屏宽算 `aspectRatio = cellWidth / cellHeight` ③ 文案与按钮间固定 `SizedBox(8)` |
| **勿** | 只调小 padding 不删 Spacer；Promo 横滑卡同理勿用 `Spacer` 推按钮 |
| **案例** | Ordiio `maora_coin_store_layer.dart`（2026-07-06 对话批次） |

## PageView Tab 子页顶部安全区不一致

| 项 | 说明 |
|----|------|
| **现象** | 同一 Tab Shell 内，**Tab1 标题/首行内容顶到状态栏/刘海**，Tab2 正常留白 |
| **根因** | PageView 各子页 **壳层不统一**：有的用 **`CustomScrollView` + 自绘 title band**（无 `SafeArea` / `AppBar`），有的用 **`Scaffold + AppBar`**（系统自动 `MediaQuery.padding.top`） |
| **修复** | **对齐已有正确 Tab**：改 **`Scaffold(backgroundColor: Colors.transparent)` + `AppBar(backgroundColor: Colors.transparent, title: …)`**；删掉重复的自定义 title sliver/band，内容进 `body` |
| **适用** | `PageView` / `IndexedStack` + 多 Tab 一级页；外层 Shell **未**包 `SafeArea(top: true)` |
| **勿** | ① 只给首 sliver 手算 `MediaQuery.padding.top` 而另一 Tab 仍用 AppBar（后续难维护）<br>② 在外层 PageView 统一 `SafeArea` 却保留内层重复 title band<br>③ 误以为底栏 `SafeArea(top: false)` 会帮 body 顶距 |
| **案例** | Inkloo Tab1 `uy_script_tab_view_pj.dart` 对齐 Tab2 `uy_shelf_tab_view_pj.dart`（2026-07-02 对话批次） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md` |

## Skinoo GemStore 内购双区 + 溢出（ocean blob · 2026-07-03）

| 项 | 说明 |
|----|------|
| **现象** | ① 促销卡 `BOTTOM OVERFLOWED BY 27px`（固定 `SizedBox(height:168)`）<br>② `Limited-time offers` 分区标题 `RenderFlex overflowed 54px` 右侧<br>③ Regular 网格卡底溢 ~8px；blob 阴影右上角被 GridView 裁切 |
| **根因** | 促销定高低于 intrinsic 内容；`IkbsySectionIksHeaderby` 标题 Row 无 `Expanded`；`childAspectRatio` 过大 + 卡片纵向堆叠过高；`IkbsyBlobIksCardby` 背层 `top:8 right:-6` 超出网格单元 |
| **修复** | Regular：单行 `N coins` + 自适应 `aspectRatio`（`<340`→1.26 else 1.34）+ 单元 padding；Promo：`ListView.horizontal` 高 **172** + 渐变横卡 + `OutlinedButton`；分区标题 `Expanded`+`ellipsis`+可选副标题；Deal/Top pick 角标卡内定位 |
| **差异化** | Regular 白 blob 网格 + `FilledButton`；Promo 渐变横滑 + 左色条 + `Save %` + `Get deal ·` |
| **测试** | `test/flows/gem_store_test.dart` — 320/375/390 无 overflow |
| **文件** | `ikbsy_gem_iks_store_kp.dart` · `ikbsy_shared_iks_widgets_me.dart` |
| **详录** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-gemstore-ui-polish-20260703.md` |

---

## Inkloo Browse Drills 弹窗美化（dusty rose · 87-0702）

> 前缀 `uyipj` · 对齐 §Inkloo dusty-rose Bottom Sheet 范式（Shelf Filter / Stroke Log）

| 项 | 说明 |
|----|------|
| **现象** | Drill Picker 仅居中标题 + 裸 `ListTile` + 灰底字母栏；列表稀疏、无交互层次 |
| **模式** | **同包已精修 sheet 为模板**（`_UyShelfFilterSheetPj` / `_UyHabitLogSheetPj`） |
| **顶栏** | handle · **listOl** 40×40 槽 · `Browse Drills` + 副标题「Pick from alphabet index · {style}」· **xmark 关闭** |
| **字母条** | primary 圆徽章 + 动态 copy（`N drills on shelf X` / 空字母 **`Letter X · empty shelf`**） |
| **列表** | **`_UyDrillPickerCardPj`**：`surfaceContainerHighest` 卡 + 书体 icon + meta chip（style/stage/grid）+ footer 一行 + premium **coins pill** + chevron |
| **索引** | 圆角容器；**有 drill 字母** `primaryContainer` 浅底；选中 **primary pill + shadow** |
| **空态** | 圆形容器 bookOpen + 居中说明；**header 与 center 勿重复同一句 empty copy**（见 widget test 条） |
| **文件** | `uy_modals_pj.dart` · `uyShowDrillPickerPj` · `_UyDrillPickerBodyPj` |
| **案例** | Inkloo（2026-07-02 对话批次） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-DrillPicker与填表页精修.md` |

---

## Inkloo Template Fill 字格 GridView 空荡（hint + 固定行高）

| 项 | 说明 |
|----|------|
| **现象** | 填表页字格无 placeholder；2×2 时单格 ~170px 高；Reflection / Stroke 与字格之间大片留白 |
| **根因** | `SliverGridDelegateWithFixedCrossAxisCount` **默认 `childAspectRatio: 1`** → 格宽≈格高；各区块 **`padding: 16`** 叠加 |
| **修复** | ① 字格 **`mainAxisExtent: 52`**（与 `childAspectRatio` 互斥，二选一）<br>② 每格 **`hintText: 'Char ${i+1}'`** + 分区标题 **Character Grid** + 说明行<br>③ Reflection hint + Stroke hint；两字段 **同组 8px**；Reflection **`minLines: 2`**<br>④ 抽 **`_uyFieldDecorationPj`**（filled · 圆角 12 · outline/focus 统一） |
| **勿** | 只加 hint 不改 `mainAxisExtent`（仍显空）；Reflection 仍 `minLines: 3` 撑高 |
| **文件** | `uy_template_fill_view_pj.dart` |
| **案例** | Inkloo Archive Review / Horizontal Sweep 等 drill 填表（2026-07-02 对话批次） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-DrillPicker与填表页精修.md` |

## Inkloo corner blob 右上角顺时针 90°（dusty rose · 87-0702）

> 视觉锁：`uy_corner_blob_ro_pj.png` 用于 **top-trailing + bottom-leading** 装饰；同一张 raster，两角朝向须不同才自然。

| 项 | 说明 |
|----|------|
| **现象** | Splash / Tab Shell / Coin Store 等页 **右上角 blob 与左下角同向**，贴角后形态别扭、不像 organic accent |
| **根因** | 多处 `Image.asset(uyCornerBlobPj)` 直接复用，未区分 corner 朝向 |
| **修复** | 抽 **`UyCornerBlobDecorPj`**（`uy_ui_helpers_pj.dart`）：`uyTopRightPj: true` 时包 **`RotatedBox(quarterTurns: 1)`**（Flutter 正 quarter = **顺时针 90°**）；左下角默认不转 |
| **落点** | `UyShellBackgroundPj`（三 Tab 共用）· `uy_coin_store_view_pj.dart`（页背景 + Promo 大卡右上）；Splash 已移除角 blob |
| **dark** | shell / 页级角 blob **隐藏**，见 §Inkloo dark 隐藏 shell corner blob |
| **勿** | 各页手写 `Transform.rotate` 散落；**勿**改 PNG 源文件（保持 lib-first 单 asset） |
| **测试** | `shell_background_test.dart` · `splash_screen_test.dart` · `coin_store_test.dart` 无需改断言（仅视觉层） |
| **案例** | Inkloo（2026-07-02 对话批次 · corner blob 朝向精修） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-UI精修.md` §corner blob |

**复用原则**：工具包 dusty-rose / corner accent 类视觉锁，若 **同 blob 贴两对角**，右上角统一 **`quarterTurns: 1`**，左下角保持原图；Promo 卡内 `Positioned(top/right 负值)` 的 blob 亦算右上角变体。

## Inkloo Sheet Detail 卡片分区（dusty rose · 87-0702）

> 二级页 · `UyShellBackgroundPj` · 对齐 Tab 子页 Ink 卡范式

| 项 | 说明 |
|----|------|
| **现象** | 详情页 photo + label/value + `Divider` 平铺：层级弱、UUID 占屏、Character Slots 像裸数据 |
| **模式** | **`SingleChildScrollView` + `Column`** + 分区 **`_UyInkCardPj`**（`elevation:0` · `surfaceContainerHighest` · `outline@0.35` · r=12） |
| **封面** | 4:3 `ClipRRect`；无图 → 居中 icon 空态卡 |
| **字元槽** | ~~`Wrap` 编号 chip~~ → **`GridView(crossAxisCount: uyGridDensityPj)`** 只读 cell（2026-07-02 续跑）；空 `(empty)` 描边；有字 `primaryContainer@0.55` |
| **Reflection** | `uyTintedPj: true`（`primaryContainer` + primary 边） |
| **Sheet ID** | 展示 **8…4 截短** + `Clipboard` copy；保留 label **`Sheet ID`** 供 test |
| **CTA** | 底部 **`Export Summary`** `FilledButton.icon`（与 AppBar share 同 gate） |
| **动效** | 各区块 **`UyDriftFadePj`** 80ms 递增 delay |
| **案例** | Inkloo `uy_sheet_detail_view_pj.dart`（2026-07-02 对话续跑） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-UI精修.md` §Sheet Detail · **`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-详情页字格网格与移除Share.md`**

## Inkloo Sheet Detail 字格网格对齐（编辑页 ↔ 详情页 · 87-0702）

| 项 | 说明 |
|----|------|
| **现象** | 填表页 `Character Grid` 已是 N×N `GridView`；详情页 Character Slots 仍 `Wrap`/长列表 → 与 **Grid Layout** stat 语义冲突 |
| **修复** | 详情 **`_UySlotGridPj`**：`crossAxisCount: uyGridDensityPj.clamp(1,5)` · `mainAxisExtent: 52` · spacing 8（与 `uy_template_fill_view_pj.dart` 一致） |
| **cell** | Stack：左上序号 + 居中字；`shrinkWrap` + `NeverScrollableScrollPhysics` 嵌在 `SingleChildScrollView` |
| **slot 数** | 不必等于 `density²`；按列表长度铺格，末行可空 |
| **案例** | Inkloo `uy_sheet_detail_view_pj.dart`（2026-07-02 对话续跑） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-详情页字格网格与移除Share.md` §1 |

## Inkloo Shelf 列表 Hero + Stack（dusty rose · 87-0702）

| 项 | 说明 |
|----|------|
| **现象** | 默认 M3 `Card` 无描边；仅 hero + 72px 行；单条时下方大片空白；filter 无结果误用 empty 文案 |
| **模式** | 顶栏 **「N sheets saved」** + 可选 **Filtered** pill · **Latest** hero（16:10 · 图底黑渐变 · Latest/Premium 角标 · metadata pill · 圆形容器 chevron）· **`Earlier sheets`** 标题 + `_UyInkCardShellPj` 行卡 |
| **缩图空态** | `primaryContainer → surfaceContainerHighest` 渐变 + icon（勿纯灰 `tableCells`） |
| **筛选空态** | `uyFilterStyles/Stages` 非空且列表空 → **独立 copy**（勿「shelf is empty」） |
| **底距** | `ListView` **`padding bottom: 96`** 避浮动底栏挡末项 |
| **案例** | Inkloo `uy_shelf_tab_view_pj.dart`（2026-07-02 对话续跑） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-UI精修.md` §Shelf 列表 |

## Inkloo Photo Attach Sheet（dusty rose · 87-0702）

> 对齐 §Inkloo dusty-rose Bottom Sheet · Template Fill → Attach Practice Photo

| 项 | 说明 |
|----|------|
| **现象** | 裸 `Row` + 两个 `InkWell` 图标；无 handle/标题；预览态无卡片 |
| **壳** | `isScrollControlled` · `surface` · r=28 · `SafeArea(top:false)` · `SingleChildScrollView` |
| **来源** | 双卡 `_uySourceCardPj`：`surfaceContainerHighest` + outline · `UyTwoColorIconPj` · Camera/Gallery + hint |
| **预览** | 4:3 `AspectRatio` + Confirm pill + Retake |
| **文件** | `uy_modals_pj.dart` · `_UyPhotoAttachSheetPj` |
| **测试** | `practice_photo_attach_flow_test.dart` |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-填表页Modal与录音回放.md` |

## Inkloo Voice Recorder Sheet（dusty rose · 87-0702）

| 项 | 说明 |
|----|------|
| **现象** | 固定 `height: 180` + `surfaceContainerHighest` 灰条；计时 + 单钮，像点击无反应 |
| **壳** | 同 Photo Attach sheet |
| **计时区** | 渐变卡 · primary 大计时 · 录中红点 · `AnimatedSwitcher` |
| **CTA** | pill Start；录中 **error 色 Stop & Save** |
| **录音** | mono AAC · 直写目标路径 · 停录 **≥512B**（见 #08） |
| **文件** | `uy_modals_pj.dart` · `_UyVoiceRecorderPj` |
| **测试** | `voice_memo_recorder_panel_test.dart` |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-填表页Modal与录音回放.md` |

## 录音计时 UI 显示 0:00 不递增（Ordiio · 87-0706）

| 项 | 说明 |
|----|------|
| **现象** | 录中红点 + Stop & Save 已出现，但 `0:00` 永不变化 |
| **根因** | `_recordSec` 仅在 `start` 时置 0，**未** `Timer.periodic` 或 stream 驱动 `setState` |
| **修复** | `Timer.periodic(Duration(seconds: 1))` 递增；`stop()` / `dispose()` **必须** `cancel()` |
| **格式** | `分:秒`（`$min:${sec.padLeft(2,'0')}`），与视觉蓝图 tabular 计时一致 |
| **文件** | `maora_before_after_layer.dart` |
| **索引** | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Ordiio/cursor-ios-batch-Ordiio-zoneatlas-ui-voice-fix-20260706]] |

## Inkloo 填表页附加照片比例展示（87-0702）

| 项 | 说明 |
|----|------|
| **现象** | compose 页缩略图 **80×80 + `BoxFit.cover`** → 竖图只露中间横条 |
| **修复** | 全宽 **`BoxFit.contain`** + **`surfaceVariant` 底**（对齐 §附件截图 pillarbox） |
| **勿** | 固定高度裁切；仅 `contain` 无底色（易黑边） |
| **文件** | `uy_template_fill_view_pj.dart` · `_UyAttachedPhotoPreviewPj` |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-填表页Modal与录音回放.md` |

## Inkloo Customize Layout 选中态 + 面板（87-0702）

| 项 | 说明 |
|----|------|
| **现象 A** | `ActionChip` toggle 展开面板但 **chip 无选中态** → 用户以为点击无效 |
| **现象 B** | 面板裸 `Row` + `IconButton` ± · 默认 `InputDecoration` |
| **修复 A** | **`_UyActionToggleChipPj`**：primary 实底 + ✓ + shadow（同 filter tag） |
| **修复 B** | Ink 卡 **`Layout Options`** 标题行 · Grid/Slot **渐变计数卡 + 圆形 ±** · 字段走 **`_uyFieldDecorationPj`** |
| **动画** | `AnimatedCrossFade` 300ms 展开（保留） |
| **测试文案** | 保留 `Grid density` / `Header label` / `Footer note` / `Slot count` / bounds |
| **文件** | `uy_template_fill_view_pj.dart` |
| **测试** | `template_customize_panel_test.dart` |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-填表页Modal与录音回放.md` |

## Fanioo 浮动底栏 + 侧 hex 小屏重叠（87-0703）

| 项 | 说明 |
|----|------|
| **现象** | Runway 左 hex「+」/ Vaultline 右 hex「筛选」在小屏被 segment bar 挡住一部分 |
| **根因** | `Stack` + `Center(280px bar)` + `Positioned(left/right:0)` 侧钮与居中 bar 横向重叠 |
| **修复** | `LayoutBuilder` + **`Row` 分槽**（Tab0: hex+bar；Tab1: bar+hex；Profile: 仅 bar）；bar 宽 `(maxW - sideReserve).clamp(200,280)`；标签 `FittedBox(scaleDown)` |
| **勿** | 侧 icon 与 segment 用 Stack z-index 叠放 |
| **案例** | Fanioo `rtfam_tab_shell.dart`（2026-07-03） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-tab-nav-small-screen-20260703.md` |

## Fanioo Look Detail 详情图全宽自适应（87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 详情页媒体图在固定高度容器（200/160）+ `BoxFit.contain`，方图两侧留白 |
| **根因** | `rtfamSoftPhotoPreview` 强制 `height` + contain |
| **修复** | 不传 `rtfamHeight` → `Image.file(width: infinity, fit: BoxFit.fitWidth)`；ListView 内高度随比例；固定预览区（Lane Tone）仍传 height |
| **详情壳** | Hero 卡 + gold bar 分节 + `_RtfamDetailCard` slab |
| **案例** | Fanioo `rtfam_look_detail_layer.dart` · `rtfam_shared_widgets.dart` |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-look-detail-adaptive-photo-20260703.md` |

## Skinoo Glowplan 首页 + Shell FAB 精修（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 标题贴刘海；季节 chip 图标/字不居中；快捷按钮散乱；空态 Create Folder 与 FAB 重叠；FAB 默认方角 |
| **修复** | ① **`SafeArea` 自定义顶栏**（居中标题 + 右侧 Free 徽章）② **`IkbsySeasonIksChipby`** 自绘 pill（icon+label 居中）③ 进度 donut / Quick actions 进 **`IkbsyBlobIksCardby`**；去掉 Wrap 内重复 Create Folder（FAB 专责）④ scroll **`padding bottom 140`** 避 FAB 遮挡列表 ⑤ **`IkbsyShellIksFabby`** 有机圆角 + hard shadow |
| **空态 CTA 居中（续 2026-07-03）** | **勿** `IkbsyEmptyIksZenby(iksReserveTrailingKp: 72)` 单侧右 padding——会导致 Create Folder **左偏**；CTA 与标题同轴 **`width: infinity` 对称 padding** 即可 |
| **Quick actions 禁用对比度（续）** | `IkbsyQuickIksActionRowby` 禁用态用 **`outline` 色** + 图标槽降饱和；勿 `onSurface @ 0.38` |
| **Quick actions 禁用提示（续 2026-07-03）** | 加 **`iksDisabledHintMe`**；禁用时 **`onTap` 仍响应** → **`iksShowSnackMe` SnackBar**；勿 `onTap:null` 静默 |
| **测试** | 创建：`scrollUntilVisible(Create Folder)` + 空态 CTA；竖滚 **`iksPrimaryVerticalScrollMe()`** |
| **Season goal 圆环（续 2026-07-03 · 定稿）** | ① **根因**：M3 `CircularProgressIndicator`+`Stack` 环恒 ~36px，改 `iksSizeMe` 无效 → **`CustomPaint` `_IkbsyDonutRingPainter` 全尺寸绘制** ② **尺寸**：**`LayoutBuilder` → `maxWidth*0.58` clamp 168–220**（勿 0.72/200–280）③ **视觉**：`StrokeCap.round` · ocean SweepGradient · blur 柔光 · 内盘 `primaryContainer@35%` · RichText **3**/7 + **`check-ins`** · **`iksMotionDuration/Curve`** ④ **stroke** `iksSizeMe*0.082` ⑤ 标签在环上方 · **`Align` 居中** |
| **案例** | Skinoo `ikbsy_glowplan_iks_home_kp.dart` · `ikbsy_tab_iks_shell_kp.dart` · `ikbsy_shared_iks_widgets_me.dart`（2026-07-03 hukess） |

## Skinoo Routine Folder Detail header + actions（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | Header blob 卡右侧大块浅蓝「占位」；四个 `OutlinedButton` Wrap 宽度不齐；空态偏上 |
| **根因** | Blob 偏移 shadow 外露 + 内容仅 Chip/两行字左对齐；未复用 Glowplan **`IkbsyQuickIksActionRowby`** |
| **修复** | ① header **`Padding(top:6, right:6)`** + 季节 icon 槽 + 双 stat tile ② Actions 进 blob 卡 list row ③ 空态 **`ConstrainedBox(minHeight: screen×0.32)`** 包 `IkbsyEmptyIksZenby` |
| **勿** | 空 routine 页继续用 Wrap `OutlinedButton`；header 仅 M3 `Chip` |
| **案例** | `ikbsy_folder_iks_detail_kp.dart`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-folder-detail-ui-20260703.md` |

## Skinoo FollowShelf 筛选 bottom sheet（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | Concern / Product Type 弹窗为默认 M3 **FilterChip**，扁平、无 handle、无 scale-in |
| **修复** | **`IkbsyFilterIksChipby`** blob 选中态；**`showGeneralDialog`** bottom + **scale 0.9→1 fade**；handle + icon 标题 + 选中计数；maxH **48%** + scroll |
| **勿** | 纯 `showModalBottomSheet` slide-only（与 visual lock 冲突） |
| **案例** | `ikbsy_modals_iks_sheets_kp.dart` `_iksFilterSheetKp`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-filter-glowplan-ui-20260703.md` |

## Skinoo Create Folder bottom sheet（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 新建 folder 弹窗为默认 M3 `ChoiceChip` + 纯 slide bottom sheet，与 filter / visual lock 不一致 |
| **修复** | **`showGeneralDialog`** bottom + **scale 0.9→1 fade**；handle + blob 头 + 副标题；**`IkbsySeasonIksChipby`**；全宽 **`SizedBox(width: MediaQuery.width)`** |
| **测试** | Key **`iks_create_folder_name_me`** / **`iks_create_folder_submit_me`**（勿 `find.text('Spring').first` 误点首页 chip） |
| **案例** | `ikbsy_modals_iks_sheets_kp.dart` `iksShowCreateFolderSheetMe`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-modals-sheet-polish-20260703.md` |

## Skinoo Check-in bottom sheet（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | Check-in 为裸 `SwitchListTile` 长列表 + 按钮在 scroll 末尾；600pt widget test 点不到 Save |
| **修复** | scale-in 壳 + AM/PM 分组卡片行 + 步骤 icon；**中间 Flexible scroll + footer pinned**（Save / Voice） |
| **测试** | Key **`iks_checkin_note_me`** / **`iks_checkin_submit_me`** |
| **勿** | 全页 `SingleChildScrollView` 包按钮；多 Scrollable 上 `scrollUntilVisible` |
| **案例** | `ikbsy_modals_iks_sheets_kp.dart` `iksShowCheckinSheetMe`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-modals-sheet-polish-20260703.md` |

## Skinoo Build routine bottom sheet（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | Build routine 为裸 `SwitchListTile` + 默认 M3 输入 + slide bottom sheet，与 Check-in / visual lock 不一致 |
| **修复** | **`showGeneralDialog`** scale-in 壳；复用 **`_IkbsyCheckinStepGroupby`** AM/PM 卡片；blob 输入框；**footer pinned Save** |
| **测试** | Key **`iks_routine_title_me`** / **`iks_routine_notes_kp`** / **`iks_routine_save_me`**；Save 前 **`ensureVisible`** |
| **勿** | 弹窗未关就 `pageBack` → 首页 `scrollUntilVisible` **Bad state: No element** |
| **案例** | `ikbsy_modals_iks_sheets_kp.dart` `iksShowRoutineBuilderSheetMe`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-modals-sheet-polish-20260703.md` |

## Skinoo Log product combo bottom sheet（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | Combo journal 为裸 `SwitchListTile` + 默认输入 + slide bottom sheet |
| **修复** | scale-in 壳；**`_IkbsyProductToggleGroupby`** 产品 icon 卡片；blob 输入；产品图 `ClipRRect` cover；**footer pinned** Gallery/Camera + Save |
| **测试** | Key **`iks_combo_name_me`** / **`iks_combo_note_kp`** / **`iks_combo_save_me`**；pinned 按钮须 **`ensureVisible`** 再 tap |
| **勿** | 仍用 **`SwitchListTile`** finder（已改卡片 + `Switch.adaptive`） |
| **案例** | `ikbsy_modals_iks_sheets_kp.dart` `iksShowComboJournalSheetKp`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-modals-sheet-polish-20260703.md` |

## Welcome 页固定 top padding 未计 Safe Area（Skinoo · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | Welcome 水滴 logo 紧贴 Dynamic Island / 状态栏；Splash 同包正常 |
| **根因** | `SingleChildScrollView` 用 **`EdgeInsets.fromLTRB(24, 48, …)`** 固定顶距，未加 `MediaQuery.padding.top`；Splash 已包 **`SafeArea`** |
| **修复** | Welcome body 外包 **`SafeArea`**；内层 padding top 改 **24**（Safe Area + 24 呼吸距） |
| **勿** | 手算 `padding.top + 48` 散落各页；与 Splash 壳层不一致 |
| **案例** | Skinoo `ikbsy_welcome_iks_layer_me.dart`（2026-07-03 hukess） |

## Welcome 协议 checkbox 与文案垂直不齐（Skinoo · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 协议 `IconButton` checkbox 高于/低于 RichText 首行 |
| **根因** | **`IconButton` 48×48 最小触控区** + `CrossAxisAlignment.start` |
| **修复** | 紧凑 **`InkWell` + `Icon(size:22)`** + Row **`CrossAxisAlignment.center`** |
| **勿** | 仅改 `center` 仍用 `IconButton` |
| **案例** | Skinoo `ikbsy_welcome_iks_layer_me.dart`（2026-07-03 hukess） |

## PageView 多 Tab 列表行距不一致（同组件不同 Tab）

| 项 | 说明 |
|----|------|
| **现象** | Tab1 列表卡片有间距，Tab2 同型行组件紧贴无缝 |
| **根因** | 一 Tab 的 `SliverList`/`ListView` 有 **`Padding(bottom: 10)`**，另一 Tab `itemBuilder` 直接 return 行 / `Dismissible` / `CheckboxListTile` |
| **修复** | 统一每条外包 **`EdgeInsets.only(bottom: 10)`**（或 `ListView.separated`）；多分支 itemBuilder 先组 widget 再统一 Padding |
| **适用** | PageView / IndexedStack 多 Tab 共用 `*Row` 组件的工具包 |
| **案例** | Bakioo `kaibu_heatshelf_kab_hub.dart` vs `kaibu_crumbvault_kab_hub.dart`（2026-07-03） |

## Skinoo Journal Combo Detail 重叠 + 占位图（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | FollowShelf 进 Journal Detail：M3 `Chip` 标签粗糙；demo `ERROR BUILD` 产品图 raw `BoxFit.contain` 撑满；底部 Export 预览标题与模板图重叠 |
| **根因** | 详情页 copy-paste 早期布局；`IkbsyComboExportIksCardby` 用 `Stack` 左上 `Padding` 叠字于 `BoxFit.contain` 模板；Journal 路由 `iksShowExportMe:false` 仍渲染 export 预览 |
| **修复** | Hero blob：季节 icon + folder pill + 类型 tag pill + quote 气泡 + 4:3 `ClipRRect cover` 产品图；**Active products / Skin concerns** 分区；export 预览仅 `iksShowExportMe` 时显示；export 卡 **`IkbsyBlobIksCardby` + 底部 gradient scrim 白字** |
| **demo 图** | `demo_mock` 的 ERROR BUILD 水印占位保留；勿换真图，仅改善 frame/cover |
| **案例** | `ikbsy_detail_iks_pages_me.dart` · `ikbsy_export_iks_preview_me.dart`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-combo-detail-ui-20260703.md` |

## Skinoo Follow Pin Detail AM/PM 列表（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | FollowShelf 进 Follow-along Detail：M3 `Chip` + 纯文本 bullet 列表；AM/PM 与 builder note 挤在单卡内 |
| **根因** | 早期 `IkbsyFollowIksDetailby` 未对齐 Folder/Combo Detail 的 blob + section 体系 |
| **修复** | Hero blob（bookmark icon + season/pinned pill）；**Morning/Evening ritual** 双 section + 逐步 icon 行（序号 + 步骤关键词 icon）；builder note 独立 section + lightbulb 气泡 |
| **案例** | `ikbsy_detail_iks_pages_me.dart` `IkbsyFollowIksDetailby`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-follow-pin-detail-ui-20260703.md` |

## Skinoo Season goal progress 弹窗（ocean+slate · 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 点 Glowplan 进度环 → 裸 bottom sheet：纯文本 Completed/Remaining/Target + `TextButton` Close |
| **修复** | 对齐 Create Folder：**`showGeneralDialog` scale-in** + 全宽壳；season icon 头 + **`IkbsyProgressIksDonutby`**；三列 stat tile；完成 banner；**FilledButton Close**（Key `iks_goal_breakdown_close_me`） |
| **案例** | `ikbsy_dialog_iks_gate_me.dart` `iksShowGoalBreakdownSheetKp`（2026-07-03 hukess） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-goal-breakdown-sheet-20260703.md` |

---

## Instant motion 0ms（视觉锁 · Nailoo + Ordiio 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | route/tab/sheet 动画与视觉锁「instant」冲突 |
| **根因** | Material 默认 280ms；`flutter_animate` stagger |
| **修复** | routes/tabs/dialogs/sheets **0 ms**；禁 Hero/AnimatedSwitcher 入场 |
| **案例** | Nailoo · Ordiio `designer-visual-lock-20260703`（2026-07-03） |

---

## Scaffold resize 与 footer viewInsets 双算（键盘 overflow）

| 项 | 说明 |
|----|------|
| **现象** | 全页表单（Report Concern 等）键盘弹起：`Column` **`overflowed by ~4px on the bottom`**；结构为 `Expanded(ListView)` + 固定底栏按钮 |
| **根因** | `Scaffold` 默认 **`resizeToAvoidBottomInset: true`** 已缩小 body 高度；底栏再 `Padding(bottom: MediaQuery.viewInsets.bottom + N)` **重复计入键盘 inset** |
| **修复** | 全页 push 路由：**勿** footer 叠 `viewInsets.bottom`；`SafeArea(top: false)` + 固定 padding；滚动区 `ListView` + `keyboardDismissBehavior: onDrag` |
| **例外** | **`showModalBottomSheet(isScrollControlled: true)`** 且父级未 resize 时，才在 sheet 内用 **`viewInsets.bottom + viewPadding.bottom`**（见 Inkloo Stroke Log 等） |
| **案例** | Paiooi `piaii_report_layer.dart`（2026-07-06） |

## bottom sheet defer controller disposal（Fanioo + Paiooi 87-0703）

| 项 | 说明 |
|----|------|
| **现象 A** | `TextEditingController was used after being disposed` |
| **现象 B** | sheet 关闭时 **`Looking up a deactivated widget's ancestor is unsafe`**；栈指向 `dispose` → `ModalRoute.of(context)` |
| **根因** | `await showModalBottomSheet` 外层立即 dispose；**`defer*ControllerDisposal` 内用 `ModalRoute.of(context)`** — pop 动画未结束或 **dispose 阶段 context 已 deactivate** |
| **修复** | sheet 独立 StatefulWidget；**defer helper 只收 `Animation<double>? routeAnimation`**，勿传 BuildContext；**`didChangeDependencies` 缓存 route animation**（如 `PiaiiSheetiiRouteAnimMixin`）；pop 前 `FocusScope.of(context).unfocus()`；**FocusNode 字段直初始化**，勿 `late` + initState（热重载易 `LateInitializationError`） |
| **案例** | Fanioo `sheet-textfield-dispose` · Paiooi `dialog-textfield`（2026-07-03–04）· Paiooi `piaiiDeferiiControllerDisposal` + mixin（2026-07-06） |

## 2 列解锁网格卡 Column + Spacer 纵向溢出

| 项 | 说明 |
|----|------|
| **现象** | `GridView` 固定 `mainAxisExtent` 内 `PiaiiSquircleiiCard` Column **`overflowed ~10px on the bottom`**；约束约 `w=133, h=128`（格高 − 卡 padding） |
| **根因** | title + 多行 subtitle + **`Spacer()`** + `FilledButton` 总高 > 内容区；窄宽 subtitle 换行加剧 |
| **修复** | 略增 **`mainAxisExtent`**；卡 **`Positioned.fill`**；subtitle 改 **`Expanded` + maxLines/ellipsis**；按钮 **`visualDensity: compact`**；减小卡 padding |
| **案例** | Paiooi `piaii_shortcuts_unlock_layer.dart` Unlock Shortcuts（2026-07-06） |

## Bottom sheet 键盘弹起勿条件卸组件（失焦自动关键盘）

| 项 | 说明 |
|----|------|
| **现象** | 点 sheet 内 `TextField` → 键盘闪一下立刻收起；或输入框被顶出视野 |
| **根因** | `build` 内读 **`MediaQuery.viewInsets.bottom > 0`** 做 **`if (!keyboardOpen) Header...`** → 键盘动画触发 rebuild → 输入组件被卸载/重建 → **FocusNode 失焦** |
| **伴随误修** | sheet 内 **`AnimatedPadding(bottom: viewInsets)`** 与外层 padding **双算**；PPM 预览 badge 进 Row 导致输入时布局跳动 |
| **修复** | ① **稳定 widget 树**（键盘态不 hide Hero/日期等）② **`showModalBottomSheet(isScrollControlled: true)`** builder 外层 **`Padding(bottom: viewInsets.bottom)`** ③ 内层 **`ConstrainedBox` + `SingleChildScrollView`** ④ `FocusNode` + 延迟 **`Scrollable.ensureVisible`** ⑤ 动态预览（badge）放**独立行** |
| **勿** | 用 viewInsets 切换两套 UI；sheet 内外同时 AnimatedPadding |
| **案例** | Paiooi `_PiaiiVaultSaveiiSheet` · `PiaiiSheetiiScrollBody`（2026-07-06） |
| **索引** | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Paiooi/cursor-ios-batch-Paiooi-bandtree-vault-sheet-ui-20260706]] |

---

## 87-0703 批次七包 UI 案例索引（提纯溯源）

| 主题 | 案例包 |
|------|--------|
| GlobalBackground + 透明 push | Bakioo · Fanioo · Nailoo · Ordiio · Skinoo · Swaioo · Wardio |
| Shell FAB 同 Scaffold | 六包（Swaioo 无 FAB） |
| 375pt chip Wrap | 七包 |
| FilterChip primary+onPrimary | Nailoo · Ordiio · Swaioo |
| Coin Store 双区 grid+promo | Fanioo · Skinoo |

单包细节： `1_项目/A-Crush/cursor-ios-batch/_sessions/<项目>/cursor-ios-batch-*-designer-visual-lock-*.md`

---

## Gallery 选图须 copy 到 `user_media/photos` 相对路径根

| 项 | 说明 |
|----|------|
| **现象** | 相册/相机选图后预览空、详情 null、`resolveMediaFile` 失败 |
| **根因** | `path.startsWith(documentsDir)` 跳过复制，但 relative path 假定文件在 `user_media/photos/` |
| **修复** | 仅当 path 已在 `*PhotoDir()` 下才 skip；否则 **copy** 到 `user_media/photos/`；相机 **始终** `writeAsBytes` 到 photo dir；预览加 **`ValueKey(photoPath)`** 强制刷新 |
| **案例** | Fanioo `compose-photo-interaction` · Wardio `hukess-mirror-photo-dual-source`（2026-07-03） |

---

## 几何背景上辅助字勿裸用 `outline`（Paiooi 2026-07-06）

| 项 | 说明 |
|----|------|
| **现象** | 分区标题、列表副标题、弹窗 hint 在 patterned 浅底上发灰难读；渐变 Hero 上 PPM 徽章绿字叠青底 |
| **根因** | `colorScheme.outline`（~`#64748B`）对比不足；状态色半透明 badge 与渐变背景撞色 |
| **修复** | ① 抽 `piaiiCaptioniiColor`（浅底 `#475569`）替换 `bodySmall`/`labelSmall` 的 outline；② 渐变头用 `piaiiOnGradientiiMuted`；③ 深色导出帧用固定 `piaiiDarkCardii*` 而非 Theme 字色；④ 渐变上 badge 加 `piaiiOnDarkii`（深底+白字） |
| **案例** | Paiooi 全包扫 `outline` · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Paiooi/cursor-ios-batch-Paiooi-export-contrast-ui-20260706]] |

---

## 关联

- Dialog TextField 退场：`2_领域/App-Store-审核风控/a面研发checklist/06-Flutter对话框输入框/SKILL.md`
- 批次错题本：`cursor-ios-batch/docs/Flutter常见陷阱.md`

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
