# cursor-ios-batch · build.agent stream-json 过程日志（20260709）

## 问题

默认 `agent -p` 使用 `text` 输出格式，stdout 在任务结束前几乎无增量 → `.agent-last-run.log` 长期空文件，只能靠心跳猜状态；Hathoo 第 1 次跑满 600s 被 `phase_timeout` 杀进程时日志仅一行。

## 改动（仓库）

| 模块 | 内容 |
|------|------|
| `cursor_runner.py` | 默认 `--output-format stream-json --stream-partial-output`；落盘 `.agent-last-run.log` + `.agent-last-run.jsonl` + `.agent-last-prompt.md` |
| `config.py` / `config.*.example` | `agent_output_format`、`agent_stream_partial`、`agent_phase_timeout_sec` 等 |
| `docs/Cursor无头CLI与Agent日志.md` | 排障与手动调试 |

本地 `config/config.yaml`（gitignore）示例：`agent_phase_timeout_sec: 2400` 供 h5 长任务。

## ToolCall 日志：消除 unknown

**原则**：映射不了就直接显示 stream-json 里的 `*ToolCall` 名 + `args` 可抽字段，永不写 `unknown`。

实现：`cursor_runner._find_tool_node()` 遍历 `tool_call` 中任意 `*ToolCall`；`_format_tool_started` / `_format_tool_completed` 泛化解析。

### CLI 工具类型来源（命令，非猜）

```bash
agent --version
agent --help          # -p Has access to all tools, including write and shell
```

已安装包枚举（2026.07.08-0c04a8a）：

```bash
VER=$(agent --version)
rg -o '"[a-zA-Z]+ToolCall"' \
  "$HOME/.local/share/cursor-agent/versions/$VER" | sed 's/"//g' | sort -u
```

约 36 种；Hathoo 单次实际用到：`read` / `shell` / `edit` / `glob` / `grep`。官方文档仅详述 `readToolCall`/`writeToolCall`；写文件主力为 `editToolCall`。

日志示例：

```
🔧 工具 #6: shellToolCall · Run flutter analyze on Hathoo project
   ✅ exit=0 · No issues found!
🔧 工具 #27: editToolCall · hrvo_entry.htm
   ✅ 已编辑 +11/-7 行
```

## 排障要点

| 现象 | 处理 |
|------|------|
| 日志仍空 | 确认 `agent_output_format: stream-json` |
| phase_timeout 误杀 | 拉长 `agent_phase_timeout_sec`；h5 建议 ≥2400 |
| Connection lost | CLI 内建重连；进程未退出则仍在跑 |
| idle_timeout | 拉长 `agent_idle_timeout_sec` |

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/索引-V3-skill单Agent]]
- [[2_领域/cursor-ios-batch-流水线/V3-build-agent-stream-json-pitfalls-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/Hathoo/cursor-ios-batch-Hathoo-build-agent-续跑-20260709]]
