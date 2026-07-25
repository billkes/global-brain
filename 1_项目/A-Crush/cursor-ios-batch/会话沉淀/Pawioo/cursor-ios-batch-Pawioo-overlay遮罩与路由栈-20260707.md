# Pawioo · Overlay 遮罩修复 + 流水线 audit-5d

> 2026-07-07

## 问题

Filter sheet / Legal 弹窗遮罩不透明（灰屏）。

## 包内修复

- `paaow_core.js`：`OVERLAY_PATHS`、`_overlayBase`、`dispatch` 叠加 base+overlay
- `paaow_render.js`：filter 打开时同步 editState；叠加态跳过重复 bind

## 流水线反哺

见领域笔记 [[2_领域/cursor-ios-batch-流水线/h5-overlay-router-stack-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-overlay-router-stack-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
