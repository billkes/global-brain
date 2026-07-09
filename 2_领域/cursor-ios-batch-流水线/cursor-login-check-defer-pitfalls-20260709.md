# Cursor 登录检查 · 批次入口误触发 pitfalls（20260709）

## 1. 非 Agent 步骤仍等 15s

- **现象**：选 `6-10` / `plan.gate` 续跑，开头固定「正在检查 Cursor 登录状态…」。
- **根因**：`orchestrator.run_mixed_batch` 无条件 `ensure_cursor_ready`。
- **修复**：检查挪到 `run_agent()`；仅调用 Agent 前执行。

## 2. 固定 sleep 而非 wait

- **现象**：`cursor status` 秒回仍白等满 `cursor_status_timeout`（默认 15s）。
- **现状**：延后后仅 build.agent 路径触发；后续可改为 `proc.wait(timeout=…)` 提前返回（未做）。

## 3. 同进程多 Agent 重复检查

- **修复**：`ensure_cursor_ready` 内 `_cursor_ready_verified` 缓存，legacy 多步 Agent 不重复跑 CLI。

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-cursor-login延后检查-20260709]]
