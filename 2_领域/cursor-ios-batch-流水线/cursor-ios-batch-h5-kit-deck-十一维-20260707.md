# h5_shell H5 Kit 十一维抽卡（流水线规范摘要）

> 跨包通用 · 20260707 定稿

## 分工

| CSV 列组 | 约束对象 |
|----------|----------|
| `状态管理` / `架构模式` | Flutter 壳 only |
| `kitAtomSet`…`kitMotionApproach`（8） | H5 微组件库 |
| `h5StateModel` / `h5RouterPattern` / `h5ScreenPattern`（3） | H5 业务状态与屏架构 |
| `h5VaultPattern` | 登记 JSON 字段，由编程人设 dim-7 派生，非 CSV 列 |

## fill 命令

`batch task fill` → `draw_h5_kit_to_csv` 写入 11 列 + `h5-kit-combo-ledger.json`。

## Gate（软警告）

命名法、atom 词根、JS namespace、state/router/screen 代码特征、跨包 CSS 类 Jaccard > 0.7。

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-h5-kit-deck-scheme-b-20260707]]
