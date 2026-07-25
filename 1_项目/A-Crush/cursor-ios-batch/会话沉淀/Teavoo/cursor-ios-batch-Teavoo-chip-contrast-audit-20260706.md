# Teavoo audit-extra-3 chip-contrast（2026-07-06）

## 现象
`FttezWhitelistPrimitives.fttezRailChip` 未选态写死浅色 `#EDE6DC` + 边框 `#8A7A6E`，暗色模式下继承 `onSurface` `#F0EBE4` 浅字，对比仅 **1.04:1**（FAIL）。

## 修复
- `fttezRailChip` 增 `fttezCtx`，未选 `surfaceContainerHighest` + `onSurface` + `outline`；选中 `primaryContainer` + `onSurface` + `primary` 边框；文案 `titleSmall`。
- `FttezToneConstants.fttezBuildTheme` 补 `chipTheme`（pinned strip `Chip` 同步）。
- Discover/Ledger/Voyage 全部调用点传入 `context`/`fttezSheetCtx`/`fttezStCtx`。

## WCAG（未选 text vs surfaceVariant）
| 模式 | onSurface | surfaceVariant | 比值 |
|------|-----------|----------------|------|
| light | `#2A221C` | `#EDE6DC` | 12.61:1 |
| dark | `#F0EBE4` | `#2A2622` | 12.66:1 |

## 适用
自定义 rail chip + 视觉锁 `chipSpec.unselectedBg=surfaceVariant` 的 Teavoo 批次；与 Temioo/Mockoo 主题级方案一致。

## 导航
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/cursor-ios-batch-Temioo-chip-contrast-audit-20260706]]
- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]]
