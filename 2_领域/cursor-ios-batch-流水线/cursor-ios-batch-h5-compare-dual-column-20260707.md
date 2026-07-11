# cursor-ios-batch H5 Compare 双列布局审计（20260707）

## 结论
- `#/journal/compare` 审计项要求：**390pt 双列各 ≥48% 宽**、**meta 行跨列对齐**、**375pt 纵向 stack**。
- `flex: 1` 双列在带 `padding: 16px` 容器内仅约 **44% viewport**（内区约 48%），且断点写 **360px** 会与视觉蓝图/审计计划的 **375pt** 不一致。

## 修复模式
- 外层：`display: grid; grid-template-columns: minmax(0, 48%) minmax(0, 48%); justify-content: space-between;`
- 内层：每列用 **固定 min-height 的 meta 槽**（title / day / chips / signals / memo）保证左右行对齐；chip 行 `flex-wrap: wrap`。
- 断点：`@media (max-width: 375px) { grid-template-columns: 1fr; }`

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
