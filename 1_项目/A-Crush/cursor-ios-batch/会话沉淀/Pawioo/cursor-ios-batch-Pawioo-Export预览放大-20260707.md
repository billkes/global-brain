# Pawioo · Export 预览卡片放大（全宽 + 固定比例 + 可滚动）

> 2026-07-07

## 需求

Export preview（`#/household/export-preview`）预览卡片放大显示：**宽度不限制**，**保持 2:3 比例**（与导出 canvas 1080×1620 一致），且**页面可滚动**（卡片全宽后高度常超出视口）。

## 现象

1. 预览卡片居中、左右留白大，视觉上约 300px 宽；首次改 CSS 后用户反馈「没有变化」
2. 放大后需能上下滑动查看完整卡片，且不被底部 footer 遮挡

## 根因

1. `.c-paaow-export-card` 仍带 **`max-width: 300px`**，锁死预览宽度
2. 页面用通用 `c-paaow-scroll-pad`，未走 export 专用滚动区
3. 初版 `.c-paaow-export-scroll` 用 **flex 列布局**，卡片可能被压缩而非撑开滚动高度
4. `padding` 简写若含 `bottom: 0` 会**覆盖** footer 留白规则
5. H5 资源变更需 **Stop → 全量 Run**；Hot Reload 不刷新 `assets/paaow_vault/` 内 CSS/JS

## 修复

| 文件 | 变更 |
|------|------|
| `paaow_baseline.css` | `.c-paaow-export-card`：删 `max-width: 300px`、`margin: 0 auto`；`width: 100%`、`aspect-ratio: 2/3`、`flex-shrink: 0` |
| `paaow_baseline.css` | `.c-paaow-export-scroll`：仅设 top/left/right padding（12px）；**不用 flex** |
| `paaow_baseline.css` | `.c-paaow-page--full:has(.c-paaow-footer-bar) > .c-paaow-scroll-body.c-paaow-export-scroll`：对齐 store 页滚动模式（`overflow-y: auto`、`min-height: 0`、`touch-action: pan-y`、`overscroll-behavior-y: contain`）；`padding-bottom: calc(120px + safe-area)` |
| `paaow_baseline.css` | `touch-action: pan-y` 白名单补 `.c-paaow-export-scroll` |
| `paaow_render.js` | `renderExportPreview` 滚动容器：`c-paaow-scroll-pad` → **`c-paaow-export-scroll`** |

## 验收

- 卡片近全宽（左右各约 12px 边距），高度按 2:3 等比
- 内容超出视口时，预览区可 **pan-y 上下滚动**；底部不被 footer 挡住
- Publish to Photos 仍 rasterize `#export-card-root`，WYSIWYG 不变

## 参照

- Store 页可滚动容器：`.c-paaow-store-page > .c-paaow-scroll-body`（同文件）
- 比例/导出 canvas：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export预览与去风味双击-20260707]]
- 导出尺寸：`paaow_core.js` → `EXPORT_W=1080`、`EXPORT_H=1620`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export预览与去风味双击-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]]
- [[MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
