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

## ChoiceChip 选中对比度不足

| 项 | 说明 |
|----|------|
| **现象** | Reseller tier 选中：浅蓝底 + 白字/勾选，几乎不可读 |
| **根因** | `selectedColor: primaryContainer` 默认 label 色对比不够 |
| **修复** | `selectedColor: primary` + `labelStyle` 显式 **`onPrimary`**；可 `showCheckmark: false` |
| **适用** | Calm Mark tier / client / mood chips |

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
| **案例** | Passoo `wnpau_wn_splash_layer.dart`（2026-06-30） |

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

## 关联

- Dialog TextField 退场：`02_audit_risk/a面研发checklist/06-Flutter对话框输入框/SKILL.md`
- 批次错题本：`cursor-ios-batch/docs/Flutter常见陷阱.md`
