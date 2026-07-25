# Paiooi — 导出卡片对比度与 CalmDesk 链接列表美化

**日期：** 2026-07-06  
**包：** Paiooi（活跃，`task.csv` + `output/Paiooi-Flutter`）  
**范围：** Seasonal Recap 预览、Reading Detail、Export Countdown、CalmDesk 菜单、全项目辅助文字对比度

## 背景

用户反馈多页面对比度不足、导出预览卡片文字不可读、几何背景上列表扁平。本对话分四轮迭代完成视觉修复。

## 1. Seasonal Recap 预览卡（`piaii_recap_layer.dart`）

### 现象
- 深色 navy 帧图上叠 `Theme.onSurface`（浅色模式 `#0D1B2A`），文字几乎不可见
- 内容贴边，底部提示与左下角装饰重叠

### 修复
- 新增 `_PiaiiRecapiiPalette`：浅色专用色（ink `#E8F4F8`、muted `#8BB8D4`、accent `#00E5FF`）
- PIL 量测 `piaii_ii_recap_frame_glyphs.png`（1024²）安全区：上 11.2%、下 22%、左右 6.8%
- `LayoutBuilder` + 比例边距；数据区半透明面板 + 分区色（PPM 青 / Best 绿 / Watch 琥珀）

## 2. 全项目对比度（`piaii_visual_theme.dart` + 多文件）

### 根因
- `colorScheme.outline`（`#64748B`）作辅助字色，在几何背景 / 半透明渐变上对比不足
- Hero 渐变上 `PiaiiPpmiiBadge` 用状态色透明底，绿字叠青渐变难读

### 修复
| 能力 | 说明 |
|------|------|
| `piaiiCaptioniiColor` | 浅底 `#475569`，深底 onSurface 78% |
| `piaiiOnGradientiiMuted/Primary` | 渐变头部白字 |
| `piaiiDarkCardii*` | 导出/回顾深色帧统一色板 |
| `PiaiiPpmiiBadge.piaiiOnDarkii` | 深底 72% + 白字 + 状态色描边 |

**波及文件：** `piaii_reading_detail_layer.dart`、`piaii_export_countdown_layer.dart`、`piaii_shared_glyphs.dart`、`piaii_modal_sheets.dart`、`piaii_nook_ledger_layer.dart`、`piaii_band_tree_layer.dart`、`piaii_tab_shell_layer.dart`、`piaii_coin_store_layer.dart`、`piaii_shortcuts_unlock_layer.dart`

### Reading Detail 要点
- 倒计时横幅改不透明白底 + `onSurface` 主数字（弃青字叠浅青渐变）
- Hero PPM 徽章 `piaiiOnDarkii: true`

## 3. CalmDesk 链接列表（`piaii_calm_desk_layer.dart`）

- 弃 `ListTile` + `PiaiiSquircleiiCard`，改用 `PiaiiActionMenuiiTile` + `PiaiiActionMenuiiSectionLabel`
- 分组：PLANNING / FEATURES / LEGAL & SUPPORT；每项独立 accent 色
- `PiaiiActionMenuiiTile` 全局升级：`surface` 实底 + 阴影 + 渐变图标槽 + 标题加粗

## 4. Export Countdown 预览（`piaii_export_countdown_layer.dart`）

### 现象
- 方形帧 1024² `BoxFit.fill` 进 4:5 出现黑色直角「画板」
- 左贴边排版、中部空洞、Living Room 暗灰难读

### 修复
| 项 | 变更 |
|----|------|
| 布局 | `AspectRatio(4/5)` + `ClipRRect(radius=14%宽)` + 底层 `piaiiDarkCardiiFallback` |
| 结构 | 顶：日历 icon + 标题 + 房间胶囊；中：居中 tabular 天数；底：PPM+区间+目标日面板 + 水印带 + Paiooi |
| 边距 | `piaiiExportCardiiInsetsFor` 10%/12% |

## 铁则（本包可复用）

1. **深色帧 overlay 禁止用 Theme 字色** — 帧图固定 navy，须 `piaiiDarkCardii*` 或专用 palette
2. **方形 PNG + 非 1:1 预览须 ClipRRect** — 否则四角不透明黑边外露
3. **帧图安全区用 PIL 量 corner/glow 再转比例 inset** — 勿拍脑袋固定 pt
4. **辅助字用 `piaiiCaptioniiColor`** — 替代裸 `outline` 于 patterned 背景
5. **WYSIWYG** — 预览与 `RepaintBoundary.toImage` 同一棵树（已遵守）

## 改动文件清单

```
Paiooi/lib/.../piaii_visual_theme.dart
Paiooi/lib/.../piaii_recap_layer.dart
Paiooi/lib/.../piaii_reading_detail_layer.dart
Paiooi/lib/.../piaii_export_countdown_layer.dart
Paiooi/lib/.../piaii_calm_desk_layer.dart
Paiooi/lib/.../piaii_shared_glyphs.dart
Paiooi/lib/.../piaii_modal_sheets.dart
Paiooi/lib/.../piaii_nook_ledger_layer.dart
Paiooi/lib/.../piaii_band_tree_layer.dart
Paiooi/lib/.../piaii_tab_shell_layer.dart
Paiooi/lib/.../piaii_coin_store_layer.dart
Paiooi/lib/.../piaii_shortcuts_unlock_layer.dart
```

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 领域：[[2_领域/iOS-Flutter-开发/Flutter-export-frame-aspect-ratio-pitfall]]
- 领域：[[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
