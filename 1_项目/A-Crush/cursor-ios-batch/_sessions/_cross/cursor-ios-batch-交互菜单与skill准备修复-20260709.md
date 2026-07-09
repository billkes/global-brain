# 交互产包菜单收敛 + skill 准备修复 · 20260709

> 批次 `87-0703-0705`；Hathoo 试跑 1-4 步验证；跨包 `_cross`。

## 背景

- 用户期望：交互入口只保留 V3 + 步骤选择；**不展示** V2 / 跳过占位图 / 批次后渲染开关
- 图资源策略硬编码：产包中占位 → 批次后 `render_image_prompts_local.py`
- Hathoo（`h5_flutter_shell`）手动试跑暴露两处阻塞

## 变更摘要

### 1. 交互产包菜单（`cli.py` / `interactive_step_run.py`）

- 删除 `_interactive_run_options()` 切换菜单
- 固定：`skip_images=False`、`legacy_pipeline=False`、`render_images` 等价于批次末自动渲染（`no_render_images` 仅 CLI 维护者）
- 产包模式：`[1]` 一键 · `[2]` 选步骤 · `[3]` 续跑 · `[4]` 断点 · `[5]` 重跑 · `[6]` force
- `config.no_render_images` 新增字段

### 2. skill.design 失败：`_TeeStream` 无 `encoding`

**现象**：`'_TeeStream' object has no attribute 'encoding'`（ui-ux-pro-max `design_system.py` 导入时读 `sys.stdout.encoding`）。

**修复**：`batch_log._TeeStream.__getattr__` 委托 primary stream；回归测试 `test_run_skill_design_inside_batch_log_session`。

### 3. design-system pages 路径文案

**现象**：产物在 `design-system/hathoo/pages/*.md`，prompt/brief 写 `design-system/pages/*.md`。

**修复**：`pages_glob_rel_from_master()`；`设计系统建议.md` / `skill-adapt` / `phase_programmer.txt` 统一为 `design-system/*/pages/*.md` 或包级路径。

### 4. Hathoo 1-4 步人工检验（通过）

| 步骤 | 状态 | 要点 |
|------|------|------|
| prepare.context | ✅ | `skill-input/context.json` + anti-collision |
| skill.design | ✅ | MASTER + 3 candidates + 4 page overrides |
| skill.adapt | ✅ | design-brief + selected-designer |
| lock.dimensions | ✅ | Redux+MVP 维度锁 · flutter create · 占位图+渲染 |

**说明**：只跑 `2-4` 或 `1-4` 时终端仍显示「Plan 未完成」——因未跑 `build.agent`（5-10），属预期。

## 测试

- `test_batch_log_session_tee_exposes_stdout_encoding`
- `test_run_skill_design_inside_batch_log_session`
- `test_skill_adapt_writes_brief`（pages 路径断言）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/索引-V3-skill单Agent]]
- [[2_领域/cursor-ios-batch-流水线/V3-skill准备阶段-pitfalls-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
