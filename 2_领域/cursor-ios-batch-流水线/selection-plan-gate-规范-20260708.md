# Selection Plan Gate 规范（20260708）

> Plan 阶段 §Component Selection 三向对账 + 功能必选组件 + 产包计划覆盖。

## 模块

| 文件 | 职责 |
|------|------|
| `selection_gate.py` | Plan 统一入口 `verify_selection_plan()` |
| `selection_requirements.py` | 功能信号 → 必选 kit id |
| `component_kit_index.py` | ID 解析（蓝图/锁/Overrides/计划） |

## SEL 规则（HARD，level≥1）

| ID | 规则 |
|----|------|
| SEL-001 | Selection 非空 |
| SEL-002 | 蓝图 IDs = 视觉锁 componentSelection |
| SEL-003 | 每个 Selection id 须在 Overrides 有行 |
| SEL-004 | 产包计划 §2.x 须覆盖全部 Selection id |
| SEL-005 | Overrides 不得含 Selection 外 id |
| SEL-006 | id 须在 component_kit 56 组件内 |
| SEL-REQ | 功能场景必选组件（Export/IAP/Welcome/列表/h5 shell 等） |
| SEL-020 | Overrides token 须在视觉锁 colorTokens/typographyTokens |
| SEL-H5 | h5_shell baselineReference.h5 非空 |

## STRICT 分级

| Level | 额外 HARD |
|-------|-----------|
| 1 | 上表核心（默认） |
| 2 | SEL-010 Screen Inventory 反向覆盖 |
| 3 | SEL-011 Selection screens 列必填 |

环境变量：`ENABLE_SELECTION_GATE=1` · `SELECTION_GATE_STRICT_LEVEL=1`

## 登记格式兼容（20260708 补丁）

- `baselineReference`：object `{h5: "…"}` 或 legacy string `"baseline.md#h5"`
- `componentSelection`：object 数组或 `category/id` 字符串数组
- 解析入口：`component_kit_index.resolve_baseline_reference()`

## 接入点

`pipeline_gates.verify_pm_ui_plan_outputs()` → `verify_selection_plan(workspace)`

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[component-kit-流水线规范]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-selection-gate-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-h5-monolith-verify与selection-compat-20260708]]
