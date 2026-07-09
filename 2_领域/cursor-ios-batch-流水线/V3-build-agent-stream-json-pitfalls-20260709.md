# V3 build.agent · stream-json 与 ToolCall 日志 pitfalls（20260709）

## 1. text 格式日志为空

- **现象**：`.agent-last-run.log` 0 字节直到进程结束或被杀。
- **修复**：`agent_output_format: stream-json` + `agent_stream_partial: true`（`cursor_runner` 默认已开）。

## 2. phase_timeout 600s 误杀 h5 长任务

- **现象**：Agent 仍在跑（含 Connection lost 重连），runner 打印 `Agent 总时长超过 600s，终止进程`。
- **修复**：`config/config.yaml` 设 `agent_phase_timeout_sec: 2400`（或更高）；该文件 gitignore，每机自建。

## 3. 工具日志显示 unknown

- **根因**：只映射 `readToolCall`/`writeToolCall`；实际还有 `shellToolCall`、`editToolCall`、`globToolCall`、`grepToolCall` 等。
- **修复**：直接显示 `*ToolCall` 名 + args 摘要；维护时用 `rg '"[a-zA-Z]+ToolCall"'` 扫已安装 agent 包 diff 新类型。

## 4. 只跑 step 5 却报「Plan 未完成」

- **根因**：`phase_pm_ui_plan` 需 step 1–7 全 done；orchestrator 后缀非 step 5 失败。
- **动作**：续跑 step `6-10` 或 `continue`。

## 5. writeToolCall vs editToolCall

- 官方 output-format 文档写 `writeToolCall`；当前 CLI（2026.07.08）改文件多为 `editToolCall`，日志解析须两者兼支持。

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-stream-json-agent-日志-20260709]]
