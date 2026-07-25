# Naiioo：Selection Gate 字符串格式崩溃与续跑（20260708）

> 包路径：`output/Naiioo-H5/Naiioo/` · `h5_shell` · 法国人 persona。

## 现象

Plan 完成后 Gate / Programmer 重试阶段崩溃：

- `selection_gate.py`：`baseline.get("h5")` 当 `baselineReference` 为 **字符串** 时 `AttributeError`
- `cursor_rules.py`：`_component_kit_body` 对字符串 `componentSelection` 条目调 `.get()`

典型登记：

```json
"baselineReference": "data/static/component_kit/baseline.md#h5"
```

## 修复

见跨包会话 [[../_cross/cursor-ios-batch-h5-monolith-verify与selection-compat-20260708]]（commit `e5dc47d`）。

修后 `verify_pm_ui_plan_outputs` → `ok: True`。

## 跑批状态（0708 末）

| 字段 | 值 |
|------|-----|
| `phase_pm_ui_plan` | done（128s） |
| `phase_programmer` | done（280s） |
| `phase_h5_agent` | done |
| `phase_auditor` | running |

Plan 产物已在 `output/Naiioo-H5/Naiioo/`；若 Auditor 中断可 `./run.sh` 断点续跑。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[../_cross/cursor-ios-batch-h5-monolith-verify与selection-compat-20260708]]
- [[2_领域/cursor-ios-batch-流水线/selection-plan-gate-规范-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
