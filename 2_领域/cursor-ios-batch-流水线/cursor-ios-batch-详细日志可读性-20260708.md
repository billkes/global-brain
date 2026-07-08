# cursor-ios-batch：详细日志可读性（2026-07-08）

> 在 [[cursor-ios-batch-log-dual-layer-20260703]] 双层框架上的 **md 复盘层** 增强；终端队列层见该文。

## 分工

| 视图 | 用途 | 机制 |
|------|------|------|
| 终端 | 跑批进度 | `batch_run_log.queue()` · Agent 提示去重 · 心跳退避 |
| `output/_reports/*详细日志.md` | 事后定位 FAIL | 分节 · PASS 折叠 · TOC · 耗时表 |

PASS 折叠 / TOC **仅在 Markdown 渲染器**（Obsidian / 浏览器）生效；终端见 `<details>` 明文。

## 模块

| 文件 | 职责 |
|------|------|
| `batch_log.py` | stdout/stderr tee；`line_needs_timestamp()`；批次结束调 enrich |
| `batch_log_enrich.py` | `fold_agent_segments` · `build_toc` · `build_phase_duration_table` |
| `cursor_runner.py` | `run_agent(..., log_section_title=)` · `_agent_hint_logged` · 心跳 schedule |
| `pipeline.py` | 各 phase 传入 `log_section_title=f"{name} · Auditor · {check_id} …"` |

## PASS 判定

Agent 段（`>>> Agent 开始` … `>>> Agent 完成/失败` 之间）：

- 含 `FAIL` / `ERROR` / `❌` → **展开**
- 仅含 `PASS` → **`<details><summary>…</summary>`**
- 否则 neutral → 展开

## 运维

改日志模块 **不打断** 已跑批次（Python 不热重载）；**下一批** `./run.sh` 生效。勿在跑批时改 `audit_*.py` 或 `output/<包>/`。

## 导航

- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-详细日志可读性改良-20260708]]
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
