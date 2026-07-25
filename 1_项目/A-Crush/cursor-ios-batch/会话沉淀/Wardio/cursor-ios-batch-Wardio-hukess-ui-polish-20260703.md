# Wardio hukess — 四 Tab UI 精修 + FlowPanel IntrinsicHeight 修复

**Date:** 2026-07-03 · **Package:** Wardio

## 共性模式

- **空/稀页面**：FlowPanel 分区 + Section header + Material icon/KPI pill 填屏；footer 用 surface 底条。
- **合规保留**：Welcome checkbox+Continue；BlendDesk/PulseGrid 空态 CTA 文案不改（Phase 7）。
- **导航**：子页 push 统一 `wrduiPageuiRoute` 保持 GlobalBackground。

## 关键坑

`WrduiFlowuiPanel(wrduiAccentuiLeft: true)` 原实现 `IntrinsicHeight`+`Row(stretch)` → 子含 `GridView(shrinkWrap)` 必红屏。修复：**Stack + Positioned 左 3px 条**，全包 accent-left 面板受益（BlendDesk/PulseGrid/Capsule/Compose/Detail/Weekly）。

## 文件

见 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-hukess-ui-polish-session-20260703.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
