# cursor-ios-batch Selection Gate 落地会话（20260708）

> 实施 Selection 严谨化：三向 ID 对账 + 必选组件矩阵 + Plan Gate 接入（不含跑包验证）。

## 改动摘要

| 区域 | 路径 |
|------|------|
| Gate 核心 | `scripts/batch/selection_gate.py` |
| 必选矩阵 | `scripts/batch/selection_requirements.py` |
| ID 解析扩展 | `scripts/batch/component_kit_index.py` |
| 接入 | `scripts/batch/pipeline_gates.py` |
| Prompt | `prompts/flutter/phase_pm_ui_plan.txt` · `phase2_designer.txt` |
| 包级 iron-5 | `scripts/batch/cursor_rules.py` |
| 审计 | `scripts/batch/audit_checks.py` |
| 规范 | `data/static/component_kit/README.md` · Prepoo 试点 |

## 环境变量

- `ENABLE_SELECTION_GATE=0` — 跳过（回退）
- `SELECTION_GATE_STRICT_LEVEL=2|3` — 逐步加严 Screen/screens 列

## 兼容性（20260708 补丁）

- `baselineReference` 接受 **object** 或 legacy **string**（如 `baseline.md#h5`）
- `componentSelection` 接受 **object** 或 **category/id 字符串**；跳过 `baseline_h5` 等伪条目
- Overrides 表头检测修复（避免 `color_dot` 误触发 `color` 列）
- `cursor_rules.py` iron-5：`_component_kit_body` 须走 `resolve_baseline_reference()`（Naiioo 续跑崩溃补丁见 [[cursor-ios-batch-h5-monolith-verify与selection-compat-20260708]]）

## 导航

- [[2_领域/cursor-ios-batch-流水线/selection-plan-gate-规范-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
