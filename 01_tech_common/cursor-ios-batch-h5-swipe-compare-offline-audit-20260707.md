# cursor-ios-batch H5 swipe/compare 离线审计要点（20260707）

## 结论
- H5 形态下审 `swipe inline editor + compare board` 时，离线与重启可恢复要同时成立：内联保存后需立即持久化（如 `localStorage.setItem`），比较板读取与饼图统计必须基于同一份本地 entries 源。
- 仅“页面功能可点”不等于 PASS；需确认三条链同源：`Journal 编辑 -> 本地存储`、`Replay 双选回放 -> 本地 entries`、`Pie 计数 -> 本地 entries 聚合`。

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
