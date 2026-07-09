# plan.gate · Selection 同步 pitfalls（20260709）

## 1. SDK 锁定误报

- **现象**：`产包计划.md` 写 `do **not** re-pin Flutter/Dart SDK` 仍报重复锁 SDK。
- **根因**：gate 未 normalize markdown bold。
- **修复**：`pipeline_gates._line_disclaims_sdk_lock` 用 `_line_normalized_for_negation`。

## 2. SEL-002 / SEL-REQ / SEL-020 三源不一致

- **现象**：视觉锁有 `shell/bridge_toast`，蓝图/计划没有；列表屏缺 `list_view`；Overrides 用 `onMuted` 锁里无定义。
- **根因**：build.agent 三处自由写；gate 规则在 step 6 才跑。
- **修复**：
  - `selection_requirements.collect_required_selection_ids` — 生成前算必选
  - `selection_sync.sync_selection_artifacts` — plan.gate 前以 lock+signals 为准同步
  - prompt `${REQUIRED_SELECTION_BLOCK}` — step 5 注入清单

## 3. 已对齐包不必重跑 step 5

产物 sync 后 `verify_pm_ui_plan_outputs` 通过 → 直接 `./run.sh` step `6-10`。

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-stream-json-agent-日志-20260709]]
