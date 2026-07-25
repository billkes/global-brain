# Wardio hukess — 欢迎页太空 + assets 检测（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Wardio-Flutter/Wardio`

---

## Assets 检测

| 项 | 结果 |
|----|------|
| `audit_assets.py` | OK：disk=7 referenced=7 |
| `audit_placeholders.py` | OK：7 live entries，无 MD5 重复 |
| `icon_raster_wl/` | 空目录（git 已删 welcome_hero/tab_scene 等，代码未引用） |

无需补图；panel 7 张均为 Agent 真图。

---

## 欢迎页「太空」根因

- `SingleChildScrollView` + `Center` 仅水平居中，内容贴顶；下方 60%+ 仅 GlobalBackground taupe scrim，无信息层。
- 合规元素全挤在一个小 FlowPanel，视觉重量过轻。

---

## 修复

| 区域 | 做法 |
|------|------|
| **布局** | `LayoutBuilder` + `ConstrainedBox(minHeight: viewport)` + `Column(spaceBetween)`：上 hero、下 legal 面板 |
| **Hero** | 与 Splash 一致的 96pt 圆标 `Icons.style` + DM Serif 44pt 标题 + 居中副文案 |
| **功能亮点** | `Wrap` 三枚半透明 pill：Season vault / Formula metrics / Capsule export（Material icon，无新 PNG） |
| **Legal 面板** | `WrduiFlowuiPanel` level2 + staggered divider + Checkbox + Continue（`Icons.arrow_forward_rounded`） |
| **Scrim** | `welcome_wrd_taupe_scrim` 外包 `Opacity(0.38)` 对齐视觉蓝图 |

## 改动文件

- `lib/.../wrdui_welcomeui_layer.dart`
- `lib/.../wrdui_globalui_background.dart`

## 复用规则

- 欢迎页勿只用顶部小卡片；用 **viewport minHeight + spaceBetween** 或 hero/CTA 分区填满屏。
- oat+taupe 包可复用 Splash hero 圆标，避免 per-page 新 raster（视觉锁 forbid corner stickers）。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
