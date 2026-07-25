# cursor-ios-batch 详细日志可读性改良（2026-07-08）

## 背景

样本 `output/_reports/2026-07-08_14-57-87-0703-0705详细日志.md`（Naiioo 断点续跑 Auditor）约 372 行，主要噪音：

| 问题 | 表现 |
|------|------|
| Agent 模板刷屏 | 每轮 iron/audit 重复 4 行 `>>> 实时日志 / tail -f / Connection lost 提示` |
| 双重时间戳 | `[2026-07-08 14:57:34] [14:57:34] …` |
| Markdown 表格被前缀击穿 | `\| col \|` 前带 `[ts]`，Obsidian 无法渲染 |
| PASS 平权展开 | 12 个 PASS 占 ~80% 行数，FAIL 难定位 |
| 无目录 / 无分节 | 300+ 行平铺，只能 Ctrl+F |

**分层定位**（延续 [[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-log-dual-layer-20260703]]）：

- **终端 stdout**：队列进度 + 失败横幅（不改 `<details>` / TOC 渲染）
- **详细日志 md**：事后复盘（折叠 PASS、TOC、耗时表）

## 运行中改代码

| 改动对象 | 对当前批次 |
|----------|------------|
| `batch_log.py` / `batch_run_log.py` / `cursor_runner.py` / `batch_log_enrich.py` | **无影响**（已 import 进内存，下批 `./run.sh` 生效） |
| `scripts/a_side/audit_*.py` | 会影响后续 audit 子进程 |
| `output/<包>/` | 高风险，勿动 |

## 实施（两批，均已落地）

### 第一批：降噪（终端 + md 共用）

| 项 | 模块 | 行为 |
|----|------|------|
| 时间戳去重 | `batch_log.py` | 已有 `[HH:MM:SS]` / 全日期戳不再二次前缀 |
| Markdown 友好 | `batch_log.py` | `\|` / `#` / `**` 等正文行不加前缀 |
| Agent 提示去重 | `cursor_runner.py` | `tail -f` / Connection lost 每 workspace 仅首次 |
| 心跳退避 | `cursor_runner.py` | 60 → 180 → 600s（非固定 60s） |

### 第二批：md 结构化（仅详细日志）

| 项 | 模块 | 行为 |
|----|------|------|
| 分节标题 | `run_agent(log_section_title=…)` + `log_section()` | 每 Agent 前写 `### Naiioo · Auditor · iron-5 …` |
| PASS 折叠 | `batch_log_enrich.py` | 批次结束 `enrich_detailed_log()`：PASS 包 `<details>`，FAIL 展开 |
| 顶部 TOC | 同上 | 扫 `###` 生成 `## 目录` |
| 阶段耗时表 | 同上 | 读 `output/**/.build-state.json` → `## 阶段耗时` |

**收尾时机**：`batch_log_session` 写 footer 并 **关闭文件后** 再 enrich（避免句柄冲突）。

## 代码触点

```
scripts/batch/
├── batch_log.py           # tee + timestamp + enrich 触发
├── batch_log_enrich.py    # 新增：fold / TOC / duration
├── batch_run_log.py       # queue / detail 双层（未改逻辑）
├── cursor_runner.py       # run_agent(..., log_section_title=)
├── orchestrator.py        # output_base → batch_log_session
└── pipeline.py            # 各 phase run_agent 传入 section 标题
```

## 测试

`test_batch_log_report.py` · `test_batch_log_enrich.py` · `test_batch_run_log.py` · `test_cursor_runner.py` — **21 passed**（2026-07-08）。

## 后续可选

- stdout 进一步瘦身：Agent 原文只入 md、终端仅 queue 一行摘要
- 终端 `\r` 覆盖心跳（须 bypass Tee，避免污染 md）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-详细日志]]
- [[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-详细日志可读性-20260708]]
- [[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-log-dual-layer-20260703]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
