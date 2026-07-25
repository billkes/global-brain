# Swaioo UI 精修：Weekflow / 详情 / IAP / 弹窗 / Formation Photo

> 包：Swaioo · 产出：`output/Swaioo-Flutter/` · 日期：2026-07-06

## 背景

Phase 5 UI 精修：美化主列表与详情、内购差异化、统一玻璃弹窗；后续补录制弹窗防误触、Quick Fill / Save Library 美化与溢出修复、Formation photo 选择与详情补图。

## 改动摘要

### 页面美化

| 区域 | 要点 |
|------|------|
| **Weekflow** | 自定义周历单元格、pivot 选中态、Sort pill、会话卡 tier/meta chip |
| **Routine 详情** | Hero 卡、三列指标、Pivot 分隔、语音 cue 播放卡、AppBar 圆角操作钮 |
| **内购页** | Regular 改全宽横向行列表；Promo 横滑不对称 Deal 卡；余额 hero 保留 |
| **弹窗** | `SwuvaGlassuvDialogShell` 毛玻璃 + accent 条 |

### 录制弹窗（Voice Rehearsal Cue）

- `isDismissible: false` / `enableDrag: false`；录制中 `PopScope` 拦截返回
- 权限改到**首次点录制**时：`hasPermission` → `Permission.microphone.request()`
- 布局：`Expanded` + `SingleChildScrollView` 中间区，Save/Discard 底栏固定（修复 ~10px overflow）

### Quick Fill / Save to Library

- 共用 `_SwuvaSheetuvHeader`、字段描边、玻璃分区
- Save 弹窗增 Formation photo 区块（Gallery / Camera）
- Quick Fill：`Expanded` + 滚动中间区，去掉 `Spacer`（修复 ~37px overflow）

### Formation Photo

- 新增 `swuvaAttachuvFormationPhoto`（持久化已保存 routine）
- 共用 `SwuvaFormationuvAttachBlock` + `swuvaPickuvFormationPhoto`
- 落地：Pack 详情、Save Library 弹窗、Routine 详情（可补图/换图）

## 关键文件

```
Swaioo/lib/swuva_swaioo/swuva_mint_nest/
  swuva_weekflow_uv_tab.dart
  swuva_routine_uv_detail_layer.dart
  swuva_coin_uv_store_layer.dart
  swuva_pack_uv_detail_layer.dart
  swuva_modal_uv_sheets.dart
Swaioo/lib/swuva_swaioo/swuva_skin/
  swuva_dialog_uv_gate.dart
  swuva_global_uv_background.dart  # SwuvaGlassuvDialogShell
  swuva_shared_uv_widgets.dart     # Sort/Tier pill
Swaioo/lib/swuva_swaioo/swuva_sage_unit/
  swuva_routine_uv_store.dart      # attach formation + notifyListeners
```

## 踩坑

| 现象 | 根因 | 修复 |
|------|------|------|
| 录制/Quick Fill 底部黄黑条 | 固定 `height * 0.38~0.52` + `Column` + `Spacer` | 中间 `Expanded`+`SingleChildScrollView`，底栏固定 |
| 首次录制无系统权限框 | 弹窗外预检 `Permission.request` 时机不对 | 点录制时再申请；`record.hasPermission` 优先 |
| Save 无 Formation photo | Save sheet 未接 draft 选图 | `SwuvaFormationuvAttachBlock` 写 draft |
| 详情无法补 Formation photo | 无 attach API + 仅 placeholder | `swuvaAttachuvFormationPhoto` + 附件块 |

## 验收

- [ ] Weekflow / 详情 / 内购 / 四类 Dialog 视觉一致
- [ ] 录制中点遮罩/侧滑不关闭；Discard 需确认
- [ ] Quick Fill、录制结束态无 RenderFlex overflow
- [ ] Save Library / 详情 / Pack 详情均可 Gallery+Camera 选 Formation photo 并持久化

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 批次 MOC：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 布局踩坑：[[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls#Bottom sheet 固定高 Column 小屏溢出]]
- 归档历史：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
