# Fanioo 欢迎页对比度微调（2026-07-03）

## 现象

欢迎页（`RtfamWelcomeLayer`）在深色 scrim 背景上仍使用系统浅色主题的 `onSurface` 深色字，导致标题、副文案、协议 Checkbox 文案、Agree 按钮（尤其 disabled）几乎不可读。

## 根因

- `RtfamGlobalShell(rtfamShowWelcomeScrim: true)` 背景图本身偏暗，且原先用 `rtfamImageScrim(context)` 按主题混色——浅色模式下叠加深色 scrim，前景仍走浅色主题字色，双重失配。
- `FilledButton` / `Checkbox` 未针对暗底单独设色，disabled 态对比度极低。

## 修复

| 区域 | 做法 |
|------|------|
| 背景 | 去掉主题混色；固定黑色渐变遮罩 28%→52%，压住纹理 |
| 前景字 | 欢迎页固定 light-on-dark：`#F8FAFC` 标题 / `#CBD5E1` 正文 |
| 协议链接 | `#FCD34D` 高亮金 + 下划线 |
| Checkbox | 白描边 1.5pt；选中 secondary 金底 + onSecondary 勾 |
| Agree | 启用 secondary 金底；禁用半透明白底 + 55% 白字 |

## 文件

- `lib/rtfam_fanioo/rtfam_skin/rtfam_global_shell.dart`
- `lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_welcome_layer.dart`

## 复用规则

- **暗底全屏页**（welcome / splash 类 scrim 图）：前景 ink **不要**盲跟 `Theme.of(context).textTheme` 的 `onSurface`；按背景实际明度 pin 浅色字或加固定 gradient scrim。
- 金色 CTA / 选中态：按钮字用 `onSecondary` 或 `rtfamOnAccent(fill)`，勿用 `onPrimary`（cream on gold 不足）。
- 视觉蓝图「scrim @ 35%」≈ 固定 dark gradient overlay，优于 theme 双向 `colorBlendMode`。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
