# Fanioo 会话修复汇总（2026-07-03）

## 1. Bottom sheet TextField 红屏

**现象**：Vault Filter / Countdown sheet 关闭时 `TextEditingController was used after being disposed` → 连带 `_dependents.isEmpty`。

**根因与修复（两阶段）**：
1. `await showModalBottomSheet` 外层立刻 `ctrl.dispose()` → 改为独立 `StatefulWidget` + `rtfamPopSheet`（unfocus 后 pop）+ `rtfamDeferSheetControllerDisposal`（等 route animation `dismissed` 再 dispose）。
2. `dispose()` 内 `ModalRoute.of(context)` → widget 已 deactivate 崩溃。**须在 `didChangeDependencies()` 缓存 `ModalRoute.of(context)?.animation`，dispose 时传入 helper**（不传 context）。

**文件**：`rtfam_shared_widgets.dart`（helper）、`rtfam_modals_sheets.dart`（`_RtfamVaultFilterSheet`、`_RtfamCountdownSetupSheet`）。

## 2. permission_handler 不弹系统授权窗

**现象**：Compose Look → Gallery 直接 `No photos permission`，无系统弹窗。

**根因**：`ios/Podfile` 缺 `PERMISSION_CAMERA/MICROPHONE/PHOTOS/PHOTOS_ADD_ONLY=1`；Info.plist 文案齐全。

**修复**：`post_install` 补 `GCC_PREPROCESSOR_DEFINITIONS` → `pod install` → **全量 rebuild**（hot restart 不够）。

**Dart**：
- 选图：`!isGranted && !isLimited` 才拒绝（compose_layer 已正确）。
- 保存 Prep Card：先 `photosAddOnly`，fallback `photos`，仅 `isGranted`（prep_card_preview）。

## 3. Runway 对比度 / 美化

| 区域 | 修复 |
|------|------|
| 倒计时卡片 | 深底改用 `onPrimaryContainer` 浅色字 + 金色 hex + 阴影 |
| 底部 Tab 选中 | `onPrimary` 改 `rtfamOnAccent(secondary)` 深字配金底 |
| Lane Chip | 未选中浅灰实底 + 加粗边框/字重 |
| 草稿缩略图 | `errorBuilder` + 边框，消除 ERROR BUILD |
| 导出冷却条 | 边框 + 字重 |

**文件**：`rtfam_runway_home.dart`、`rtfam_tab_shell.dart`、`rtfam_shared_widgets.dart`（RtfamFilterChip）。

## 4. Vaultline 美化

| 区域 | 修复 |
|------|------|
| 分区标题 | lane 色条 + 数量徽章 |
| 列表卡片 | 白底、`surface` + 左侧 lane 20pt 色条 + 阴影（取代 top primary 粗条 + surfaceContainerHighest） |
| 列表行 | 自定义 InkWell 行、加粗标题、分隔线、chevron outline 色 |
| 缩略图 | 边框 + errorBuilder |
| 语音 | mic 圆形徽章 |
| 筛选空态 | hex + NO MATCHES 文案 |

**文件**：`rtfam_vaultline_home.dart`。

## 5. Welcome 欢迎页对比度

**现象**：深色 scrim 背景 + 浅色主题深色字 → 标题/协议/Agree disabled 几乎不可读。

**修复**：`rtfam_global_shell` 固定 dark gradient overlay；`rtfam_welcome_layer` pin light-on-dark 字色 + 金链 + Checkbox/Agree 显式 disabled 态。

**文件**：`rtfam_global_shell.dart`、`rtfam_welcome_layer.dart`。详见 `cursor-ios-batch-Fanioo-welcome-contrast-20260703.md`。

## 通用勿踩

- sheet/dialog 带 TextField：**禁止**外层 dispose controller；**禁止** dispose 内 `ModalRoute.of(context)`。
- permission_handler iOS：**Podfile 宏 + plist 双向**；改 Podfile 后必须 rebuild。
- `Image.file` 列表/缩略图：**必须** `errorBuilder`，否则缺图显示 ERROR BUILD。
- 深 `primaryContainer` 卡片文字：用 `onPrimaryContainer`，勿用默认 `onSurface`。
- 金色 secondary 选中态文字：用 `rtfamOnAccent(fill)`，勿用 `onPrimary`（cream on gold 对比不足）。
- 欢迎页等暗 scrim 全屏：前景 pin 浅色 ink + 固定 gradient overlay，勿跟浅色主题 `onSurface`。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
