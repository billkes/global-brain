# Ordiio · Quick Actions 逻辑 · Log/收藏修复 · Checklist Deck 预览

> 日期：2026-07-06  
> 包：`output/Ordiio-Flutter/`  
> 改动：`maora_zone_atlas_tab.dart` · `maora_before_after_layer.dart` · `maora_remix_layer.dart` · `maora_tab_shell_layer.dart` · `maora_handbook_store.dart` · `maora_tip_detail_layer.dart` · `maora_checklist_deck_tab.dart`

## 背景

用户连续反馈：ZoneAtlas Quick Actions 数据绑定、Remix 页 Log 无效、Tip Detail 收藏无即时反馈、Checklist Deck 长期空荡、预览需主题化美化且不要倾斜。

## 1. Quick Actions 三按钮数据

| 按钮 | 绑定数据 | 说明 |
|------|----------|------|
| Log Space Progress | `maoraActiveZoneId` → 该 zone **最新 tip** | 修复后传 `maoraTipId`；无 tip 提示 Save a tip first |
| Export Last Checklist | `maoraLatestTip`（全局最新，与 zone 无关） | 无 tip → SnackBar |
| Pin zone | `maoraActiveZoneId` → `maoraPinnedZones` | 超限走金币解锁 |

**不一致点**：顶部 Latest handbook entry 与 Export 均用全局 `maoraLatestTip`，Log 按 zone 最新 tip——产品层可后续统一。

## 2. Log Before-After 无效（Remix / ZoneAtlas / FAB）

**根因**：`MaoraBeforeAfterLayer._maoraSaveLog` 仅在 `maoraTipId != null` 时写 store；Remix 未保存前无 tipId，仍 toast 成功；返回 Remix 未写回 `_maoraBeforeNote` / `_maoraAfterNote`。

**修复**：

- 新增 `MaoraBeforeAfterDraft`，无 tipId 时 `Navigator.pop(draft)`
- Remix：有 `_maoraSavedTipId` 传 tipId；否则消费 draft 写本地，随 Save to Handbook 持久化
- ZoneAtlas / FAB：`maoraLatestTipForZone(zone)` 传 tipId + 初始 notes
- Store 新增 `maoraLatestTipForZone(String zoneId)`

## 3. Tip Detail 收藏点击无即时效果

**根因**：`maoraIsFavorite` 为 plain `bool`，`runInAction` 原地改字段不触发 `ObservableList` 依赖，`Observer` 不重建。

**修复**：`maoraToggleFavorite` 用 `toMap`/`fromMap` 替换 `maoraTips[index]` 新对象。

> 共性见 [[2_领域/iOS-Flutter-开发/Flutter-architecture-patterns#MobX：ObservableList 内 plain 对象字段变更不刷新 UI]]

## 4. Tip Detail 补 Log 按钮

底部 **Log Before-After**（outline）+ **Export Checklist Card**；传 `maoraTipId` 与已有 before/after 初始值。

## 5. Checklist Deck「空荡」

**误解澄清**：Export hub 已有 `Last saved: …` 即数据存在；中间空因 **预览 UI 未实现**（仅 `Spacer()`）。Export Last Checklist 跳转新页，不在本 Tab 渲染。

**实现演进**：

1. 补 `MaoraExportCardWidget` + `FittedBox` 预览
2. 主题化 Export hub（渐变条、duotone 图标、zone/budget/Fit chip、免费导出条）
3. 预览舞台：Live preview 标签、3:4 `AspectRatio`、双层直向阴影（**无 rotate**）、玫瑰边框

## 验证

- `dart analyze` 改动文件无 error

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/Flutter-architecture-patterns]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
