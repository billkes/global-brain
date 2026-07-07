# Temioo Archive 拖拽排序审计结论（2026-07-06）

## 现象

Programmer 阶段 Archive Tab 仅有 Reorder 模式切换与 drag_handle 图标，`tcizReordercizArchive` 从未被 UI 调用；排序立即写盘无防抖；Grid Settings（`widecizTileRatio` / `photocizPriority`）未在 mosaic 布局生效。

## 修复要点

| 项 | 做法 |
|----|------|
| 拖拽 | Reorder 模式下 `LongPressDraggable<String>` + `DragTarget<String>`；pickup `HapticFeedback.lightImpact()`；drop SnackBar「Archive order updated」 |
| 持久化 | MobX store `_tcizDebouncedcizPersistArchiveOrder()` → `Timer(300ms)` → `archive_sort_order_v1` |
| 过滤列表重排 | `tcizReordercizArchiveFiltered(oldIdx, newIdx)` 在 filtered 索引上映射回全量 `tcizArchivecizOrder` |
| Mosaic + Grid | `tcizGridcizUnlocked` 门控；`StaggeredGrid.count` 宽瓦片 `crossAxisCellCount: 2`；`widecizTileRatio` 映射 minHeight 112–160 |

## 审计信号

- grep `tcizReordercizArchive` 无 UI 引用 → FAIL
- grep `Timer.*300` / `debounc` 在 store 缺失 → FAIL
- `MasonryGridView` 未读 `widecizTileRatio` → FAIL

## 导航

- 上游：[[MOC-全局大脑]] · [[cursor-ios-batch-Temioo-programmer-20260706]]
