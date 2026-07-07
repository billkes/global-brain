# Teavoo Pinned Strip 拖拽排序审计结论（2026-07-06）

## 现象

Programmer 阶段 `FttezPinnedStrip` 已有 `ReorderableListView` + `pinned_strip_v1` 持久化 + 8 上限 SnackBar，但缺 **显式 500ms 长按**、**拖拽 lift haptic**、**elastic 落点动画**（仅默认 Material reorder，无 `Curves.elasticOut`）。

## 修复要点

| 项 | 做法 |
|----|------|
| 500ms 进入 reorder | 非 reorder 态 `RawGestureDetector` + `LongPressGestureRecognizer(duration: 500ms)` |
| lift/drop haptic | 进入 reorder `mediumImpact`；`onReorderStart` lift；`onReorderEnd` drop |
| elastic 落点 | drop 后 `_fttezElasticDrop(idx)` → `ScaleTransition` + `Curves.elasticOut`；拖拽中 `proxyDecorator` 抬升 + scale |
| 即时拖拽 | reorder 态 `buildDefaultDragHandles: false` + `ReorderableDragStartListener` 包裹 chip |
| 持久化 | 不变：`fttezReorderPinned` → `pinned_strip_v1`；冷启动 `fttezInit` 加载 |
| 上限 8 | Discover 模板 star：`length >= 8` → SnackBar `Pinned strip is full (8 max)` |

## 审计信号

- grep 无 `Curves.elastic` / `onReorderStart` → FAIL（落点动画与 lift haptic）
- `onLongPress` 裸 `GestureDetector` 无显式 500ms → 软 FAIL（依赖框架默认，审计宜显式）

## 导航

- 上游：[[MOC-全局大脑]] · [[cursor-ios-batch-Teavoo-programmer-20260706]]
