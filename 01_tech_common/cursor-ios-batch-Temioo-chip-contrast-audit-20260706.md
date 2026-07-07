# Temioo audit-extra-3 chip-contrast（2026-07-06）

## 现象
`TcizSidecizChip` 未选态写死浅色 `#E2E8EB` + `#1A2328`，暗色模式下若改为 `surfaceVariant` 底仍用深字，对比仅 ~1.06:1。

## 修复
- `tcizSidecizChip` 读 `ColorScheme`：未选 `surfaceContainerHighest` + `onSurface`；选中 `primaryContainer` + `onPrimaryContainer`。
- `tcizBuildcizTheme` 补 `chipTheme`（`backgroundColor` / `labelStyle.color=onSurface`），与 Mockoo 批次一致。

## WCAG（未选 text vs surfaceVariant）
| 模式 | 比值 |
|------|------|
| light | 12.91:1 |
| dark | 12.64:1 |

## 适用
自定义 side chip + 视觉锁 `chipSpec.unselectedBg=surfaceVariant` 的 A 面工具包。

## 导航
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]]
