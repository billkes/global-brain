# Pawioo · Export 预览修复 + 双击放大镜去风味

> 2026-07-07

## 1. Export 卡片比例

**现象**：Export preview 卡片 hex 边框拉伸、内容错位。

**根因**：frame PNG 为 **1024×1536（2:3）**，SVG/导出曾用 **1080×1350（4:5）**。

**修复**（`paaow_core.js` / `paaow_baseline.css`）：

- 统一导出尺寸 **1080×1620（2:3）**
- 按 frame 安全区（x:60–963, y:81–1458）缩放布局
- 去掉重复 footer（frame PNG 自带底条）
- 预览 `.c-paaow-export-card`：`aspect-ratio: 2/3`

## 2. Publish to Photos 无响应

**根因**：SVG 栅格化时嵌入整帧 PNG → blob URL 在 WKWebView 中 `onload`/`onerror` 均不触发，流程挂死。

**修复**（`paaow_core.js` / `paaow_render.js`）：

- **分层绘制**：canvas 先画 frame，再叠不含大图的 content SVG
- 12s 超时 + JPEG 0.9 输出（减小 bridge 体积）
- 点击即时 snack「Preparing settling card…」
- `bindExportPublish` 单独绑定 + 成功后 `router.dispatch` 刷新免费次数
- footer `z-index: 1100`

## 3. 快速双击出现放大镜

**现象**：任意页面快速双击出现 iOS 文本放大镜；仅 H5 CSS/JS 无效。

**依据**：《H5去风味规范.md》§1–§2（touch-callout、user-scalable、禁放大镜）。

**根因**：WKWebView 原生文本交互 + 默认 `enableZoom(true)` + 内部 double-tap 手势。

**修复（三层）**：

| 层 | 文件 | 要点 |
|----|------|------|
| H5 | `paaow_baseline.css` | `touch-action: manipulation`；`img/a/button/svg` 禁 drag |
| H5 | `paaow_entry.htm` | `contextmenu`/`selectstart`/`touchstart`/`touchend`/`dblclick` 守卫；输入框除外 |
| iOS | `PaaowFlutterViewController.swift` | swizzle `WKWebView.init` → `isTextInteractionEnabled=false`（14.5+）；禁用 scrollView 内 double-tap 手势 |
| Flutter | `paaow_dock_ao_mesh.dart` | 创建 WebView 后 `enableZoom(false)` |

**验证**：Stop → 全量 Run（Swift 变更 Hot Reload 无效）；非输入区快速双击无放大镜；输入框仍可编辑。

**注意**：H5 双击守卫应 **仅 touchend**（touchstart 会导致全局 click 失效，见 [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §3）；放大镜根治依赖 native 三层。

## 待办 / 文档差

- `视觉蓝图.md` / `本包视觉锁.json` 仍写 1080×1350，与现用 1080×1620 不一致时可同步
- 导出尺寸 / WKWebView 去风味可纳入 h5_shell Gate（见领域 pitfalls）
- 预览全宽放大见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export预览放大-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
