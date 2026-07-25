# Prepoo audit-extra-3 chip-contrast（2026-07-06）

## 结论
未选 chip 已对齐视觉锁 `chipSpec`：`ErbpvGradeerpChipbv` 背景 `surfaceVariant`、文案 `titleSmall`（`onSurface`），无需改码。

## WCAG（未选 text vs surfaceVariant）
| 模式 | onSurface | surfaceVariant | 比值 |
|------|-----------|----------------|------|
| light | `#1C2B26` | `#EBE6DD` | 11.87:1 |
| dark | `#E8EDE9` | `#252B28` | 12.18:1 |

## 覆盖
Prepare 年级/分类 chip、Journal Grade/Trip 筛选 chip 及 modal 内 Wrap 均复用 `erbpv_whitelist_erp_kit_bv.dart` 同一实现。

## 导航
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/cursor-ios-batch-Temioo-chip-contrast-audit-20260706]]
