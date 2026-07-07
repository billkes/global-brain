# Teavoo PM/UI Plan — Session Notes (2026-07-06)

## Nav fusion

PM Tab Architecture仍列 3 Tab（Discover / Ledger / Milestones），但 Designer deck 为 **drawer-first + minimal bottom**。实现以 `本包视觉锁.json → navigation.pattern = drawer_first_minimal_bottom` 为准：汉堡抽屉承载 GemStore / Toolbar Layout / Settings；底栏仅 3 图标轻标签。勿退回纯 BottomNavigationBar 无抽屉。

## Dual free-tier keys

`monetizationHook = Custom toolbar layout free quota exhausted` 与批次「主 export 走 free tier」并存：导出用 `free_remaining_v1`（3 次），工具栏布局用 `toolbar_free_v1`（3 次）；耗尽后分别为 18 / 12 coins。审计须分别验 deduct-on-success。

## Signature UI

Pinned strip **tap-hold 500ms** + `ReorderableListView` + `HapticFeedback.mediumImpact`；Discover 与 Ledger 共用；持久化 `pinned_strip_v1`；上限 8。空态 **whimsical mascot 仅 raster**，禁止 icon+raster 双显。

## Visual audit extras

本包 audit-extra 覆盖 export-wysiwyg、gemstore-layout、chip-contrast（terracotta/olive on surfaceVariant）、form-typography（hint=bodyMedium）。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
- 规范：[[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-视觉蓝图深度模板-v2]]
