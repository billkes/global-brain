# cursor-ios-batch · Cursor 登录检查延后（20260709）

## 现象

用户跑 Hathoo `6-10`（无 Agent 步骤）时，批次开头仍打印：

```text
正在检查 Cursor 登录状态（最多等 15 秒）...
```

即使 plan.gate / git / flutter 完全不依赖 Cursor CLI。

## 根因

`orchestrator.run_mixed_batch()` 在**任何非 dry-run 批次**入口无条件调用 `ensure_cursor_ready()`；且 `ensure_cursor_ready` 固定 `sleep(timeout)`（默认 15s），进程早结束也不提前返回。

## 修复

| 改动 | 说明 |
|------|------|
| 移除 `orchestrator` 批次入口检查 | 跑 6–10 不再触发 |
| `run_agent()` 开头调用 `ensure_cursor_ready` | 仅 build.agent / 其他 Agent 调用前检查 |
| `_cursor_ready_verified` 缓存 | 同进程多次 `run_agent` 只真检一次 |
| `dry_run` | 仍跳过 |

提交：`8f11daf`（`refactor(batch): Cursor 登录检查延后到 run_agent 执行前`）

## 顺带修复

`prompts._build_agent_plan_body` 误用未定义 `kwargs` 读 `required_selection_block` → 显式参数。提交：`7a5e316`。

## 导航

- [[2_领域/cursor-ios-batch-流水线/cursor-login-check-defer-pitfalls-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-6-10完成-20260709]]
