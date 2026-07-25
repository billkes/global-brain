# Paiooi Nook Vault / 读数详情 / Filter 弹窗 UI 美化

| 项 | 说明 |
|----|------|
| **范围** | Tab2 Nook Vault 列表页、Room Reading 详情页、Filter & Review bottom sheet 视觉统一 |
| **视觉基准** | 沿用 BandTree / Vault Save 已落地组件：`PiaiiOutlineiiButton`、`PiaiiPrimaryiiButton`、`PiaiiPpmiiBadge`、`PiaiiSquircleiiCard`、`PiaiiStyleiiChip`、`PiaiiSheetiiScrollBody`、渐变 Hero、`PiaiiVisualiiTheme.piaiiMotioniiDuration` |
| **Nook Vault** | `piaii_nook_ledger_layer.dart`：渐变 Hero + Readings/Checks 统计；手风琴分区（房间 icon/色、展开高亮、数量徽章）；读数/检查分行 + PPM badge；筛选条激活态 |
| **读数详情** | `piaii_reading_detail_layer.dart`：SliverAppBar 渐变（按房间色）；PPM 双击编辑改 badge；倒计时横幅；详情 icon 行卡片；附件区 outline 按钮 + 图片预览；语音备忘播放卡；底部 Export CTA |
| **Filter 弹窗** | `piaii_modal_sheets.dart` `_PiaiiFilteriiSheet`：`_PiaiiFilterSheetiiHeader` 渐变头；活跃筛选横幅；ROOM TAG 卡内 chip；From/To 日历 tile（可单清）；AND/单维逻辑提示；Clear/Apply 双按钮；`PiaiiSheetiiScrollBody` |
| **房间 glyph** | Living/Bedroom/Study Nook/Kitchen/Bath/Custom 与 BandTree 同色同 icon，三处复用本地 `_piaiiRoomiiGlyph` |
| **验证** | 三文件 `flutter analyze` 均无 issue |
| **关联会话** | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Paiooi/cursor-ios-batch-Paiooi-bandtree-vault-sheet-ui-20260706]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Paiooi/cursor-ios-batch-Paiooi-nook-ledger-filter-20260704]] |

## 改动文件

- `Paiooi/lib/piaii_paiooi/piaii_surface/piaii_spark_zone/piaii_nook_ledger_layer.dart`
- `Paiooi/lib/piaii_paiooi/piaii_surface/piaii_spark_zone/piaii_reading_detail_layer.dart`
- `Paiooi/lib/piaii_paiooi/piaii_surface/piaii_spark_zone/piaii_modal_sheets.dart`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
