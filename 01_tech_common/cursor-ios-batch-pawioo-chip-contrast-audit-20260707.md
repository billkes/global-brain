# Pawioo chip 对比度审计结论（audit-extra-3）

- H5 内 `Reference/Journal` 筛选 chip 不应复用通用按钮透明降噪禁用态；要单独定义 selected/unselected/disabled 三态 token，避免 disabled 文本在 `surfaceVariant` 上掉到 AA 以下。
- 需同时提供 `prefers-color-scheme: dark` 的 chip 对应 token，不能只靠 light token 在暗色里“继承”；否则 selected/disabled 对比度会不稳定。
- 实施要点：`selected=primary/onPrimary`、`unselected=surfaceVariant/onSurface`、`disabled=专用背景+专用文字（不靠 opacity）`，并在两种主题下维持 `>=4.5:1`。

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
