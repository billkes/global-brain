# Fanioo 底栏小屏侧按钮被挡（2026-07-03）

## 现象

- Tab1（Runway）底栏左侧 hex「+」、Tab2（Vaultline）右侧 hex「筛选」在小屏上被 segment bar 裁切/遮挡一部分。

## 根因

`rtfam_tab_shell.dart` 用 **`Stack` + `Center(280px segment bar)` + `Positioned(left/right: 0)`** 排侧按钮。375pt 减去左右 16 margin 后约 343pt，280 + 52 侧钮必然重叠（约 20px）。

## 修复

1. **`LayoutBuilder` + `Row`**：Tab0 `[hex, gap, Expanded(bar)]`；Tab1 `[Expanded(bar), gap, hex]`；Tab3 仅 `Center(bar)`。
2. **自适应 bar 宽**：`(maxWidth - sideReserve).clamp(200, 280)`，`sideReserve = 52 + 8`。
3. Tab 标签外包 **`FittedBox(scaleDown)`** 防极窄时 VAULTLINE 溢出。

## 文件

`Fanioo/lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_tab_shell.dart`

## 勿踩

- 浮动 segment + 侧 icon 勿用 Stack 居中叠放；侧 icon 与 bar 须 **Row 分槽**。
- 视觉蓝图 375pt 示意是并排关系，不是三层 z-index 叠在一起。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
