# Temioo audit-extra-1 — Export WYSIWYG 深色模式字色

**日期：** 2026-07-06  
**包：** Temioo（`output/Temioo-Flutter`）

## 审计结论

| 项 | 状态 |
|----|------|
| 预览/导出同一 `TcizExportcizCard` | ✅ |
| `RepaintBoundary` 仅包 card（阴影在 boundary 外） | ✅ |
| `export_tciz_calibration_frame.png` 可见（Stack 底 surface + frame 叠层，无灰块遮 frame） | ✅ |
| Save：`precacheImage` → `toImage(pixelRatio:3)` → `Gal.putImageBytes` → 成功后 `tcizConsumecizExportGate` | ✅ |

## 修复（audit-extra-1）

**现象：** checkpoint 列表与 session mini tile 的 `Text` 仅设 `fontSize`，深色 App 主题下继承浅色 `onSurface`，导出 cream 框内几乎不可读。

**修复：** 卡根 `DefaultTextStyle(color: tcizExportcizText)` + checkpoint/mini-tile 显式 `TcizColorcizTokens.tcizExportcizText`。

**文件：** `tciz_export_ciz_card.dart`

## 已知非阻塞

- frame PNG 磁盘 **1024×1024**，设计尺寸 **1080×1350**（`BoxFit.fill` 拉伸）；frame 仍可见，aspect 对齐属 audit-11/assets 范畴，非本项 fail。

## 导航

- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]] §固定浅色导出 frame
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
