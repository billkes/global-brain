# cursor-ios-batch：13 维 deck-combo 全局账本

> 日期：2026-07-02 · 项目：`A-Crush/cursor-ios-batch`

## 变更摘要

PM 6 维 + Designer 7 维合并为 **13 维 tuple**，由 `deck-combo-ledger.json` 全局去重；不再要求批内单维唯一，也不再对 contentpack-registry 做 60 天 PM/Designer 冷却 audit。

## 文件

| 路径 | 职责 |
|------|------|
| `scripts/batch/deck_combo_ledger.py` | ledger IO、hash、register/remove、`singleDimUsage` |
| `scripts/batch/deck_combo_picker.py` | `pick_row_dims_13()`：单维 least-used + 组合碰撞重试 |
| `scripts/batch/deck_combo_draw.py` | `draw_deck_combo_to_csv()`：`task fill` 唯一入口 |
| `data/registry/deck-combo-ledger.json` | 已登记组合与单维使用计数 |

## 规则

- **硬**：13 维 tuple 在 ledger 内全局唯一；`task audit` 校验 csv ↔ ledger 一致。
- **软**：`singleDimUsage`  spread ≥ 5 时提示单维热度失衡（不阻断）。
- **不变**：状态管理/架构/命名/编程风格仍走 `dimension-combos-ledger.json`（四维抽卡）。
- **组合空间**：约 30¹²×20 ≈ 1.06×10¹⁹（主维 30、emptyStateTone 20）。

## CLI

```bash
python3 -m batch task fill    # 四维 + 13 维一次 draw + 登记 ledger
python3 -m batch task audit   # 硬：组合唯一 + 批内架构多样性；软：单维 balance
python3 -m batch.pm_deck_ledger draw   # 别名 → 全 13 维 draw
```

已有完整 13 维行：`fill` 默认 skip 并重登记 ledger；`--force` 重抽。

## 批次 87-0701-0703

9 包已自 `task.csv` bootstrap 登记 ledger；Runioy 保留旧牌面，其余 8 包为 global combo 算法重抽结果。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
