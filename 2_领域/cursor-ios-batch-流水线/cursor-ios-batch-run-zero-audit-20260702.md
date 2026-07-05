# cursor-ios-batch：run 零检查（2026-07-02）

## 原则

- **task**：`fill` → `audit` → `ready`，所有飞书产A/主题/四维/防火墙校验只在此完成。
- **run**（`./run.sh` / `python3 -m batch`）：**零审计**，只 `load_tasks_for_run()` 解析本地 `task.csv` → 菜单 → `BatchOrchestrator`。

## 实现

- `csv_tasks.load_tasks_for_run()` — 无 `load_prod_a_registry`、无 `strict_extended`、无 repo 必填校验。
- `cli.main` 已移除 `validate_batch_firewall`、`validate_batch_dimensions`。

## 注意

产包前必须先 `task ready` 通过；run 不再二次质疑 CSV 安全性。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
