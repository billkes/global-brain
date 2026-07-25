# Paiooi NookLedger accordion + Filter & Review Sheet（audit-extra-4 · 2026-07-04）

## 现象

- NookLedger 手风琴按 room tag 展开，但 **daily checks 未走筛选**，room/date 过滤后非匹配分区仍可见。
- Filter sheet **Apply** 用 `copyWith` 的 `??` 语义，取消 room chip 后旧 `filter_room_tag_v1` 仍保留。
- 筛选零结果时仅隐藏 `ExpansionTile`，无居中 bold 空态。

## 修复

| 项 | 做法 |
|----|------|
| **Checks 筛选** | `piaiiFilterediiChecks()`：room-only → 按 tag；room+date AND → checks 仅 room；date-only（settle-in）→ checks 无 settle 字段，全部排除 |
| **Apply 覆盖** | `piaiiReplaceiiFilters: true` 让 reducer 显式写入三键 null |
| **零结果空态** | `piaiiHasiiVisibleLedgerSection()` + 根级 `PiaiiEmptyiiState`（`Center` + `textAlign: center`） |
| **Filter sheet** | `viewInsets.bottom` padding（对齐功能文档 keyboard 区） |

## 验收

- 空 vault / 筛选无匹配：`PiaiiEmptyiiState` 水平垂直居中，勿 `Padding(top: N)`。
- 手风琴：非匹配 room tag 分区 `SizedBox.shrink()`。

## 适用

- Redux `copyWith` 多键 nullable 筛选：Apply 须 **replace** 而非 merge。
- 手风琴混合 readings + checks：两路数据须共用同一 AND/OR 规则。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
