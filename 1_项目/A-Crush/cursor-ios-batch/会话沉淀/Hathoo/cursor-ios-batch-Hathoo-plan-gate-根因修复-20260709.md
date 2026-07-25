# Hathoo · plan.gate 根因修复与产物对齐（20260709）

## 问题

step 6 `plan.gate` 秒失败 4 条：SDK 误判、蓝图缺 `shell/bridge_toast`、缺 `list_view`、Overrides `onMuted` 未定义。

## 根因（流水线，非 Hathoo 单包）

1. `_line_disclaims_sdk_lock` 未 strip `**`，`do **not** re-pin` 误判
2. 必选组件只在 gate 校验，build.agent prompt 未注入
3. 视觉锁 / 蓝图 / 产包计划 三处 Selection 各写各的
4. Overrides token 与视觉锁 colorTokens 脱节

## 流水线改动

| 模块 | 改动 |
|------|------|
| `pipeline_gates.py` | SDK 否定句 normalize |
| `selection_requirements.py` | h5 加 `bridge_toast`；列表屏补 `list_view`；`format_required_selection_block` |
| `selection_sync.py` | plan.gate 前自动同步 lock/蓝图/计划 + 补 `onMuted` |
| `pipeline_v3_runner.py` | step 6 前调 sync；prompt 注入必选清单 |
| `phase_pm_ui_plan.txt` | `${REQUIRED_SELECTION_BLOCK}` |

## Hathoo 对齐状态（20260709）

- `verify_pm_ui_plan_outputs` → **通过**
- 已补：`data_display/list_view`、`shell/bridge_toast`、`onMuted`
- **不必重跑 step 5**；手动 `./run.sh` → Hathoo → `6-10`
- 续跑结果见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-6-10完成-20260709]]（11:53 全流程 ✅）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/V3-build-agent-stream-json-pitfalls-20260709]]
