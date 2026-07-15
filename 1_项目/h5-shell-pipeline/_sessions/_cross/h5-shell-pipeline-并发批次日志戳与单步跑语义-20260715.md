# h5-shell-pipeline：并发批次日志戳与单步跑语义（2026-07-15）

> batch TEST-0714 · Dawnii + Seriyy 同分钟并发跑 `preview.tabs`（步骤 8）

## 现象

1. **Dawnii 第 8 步实际成功**：`preview.tabs` → `done`（150s），产物 `_preview/dawnii-tabs-preview.html` 正常。
2. **批次汇总却显示 ❌「Plan 未完成」**：用户选的是「选择步骤跑 → 8」，只跑单步；orchestrator 用 **整个 Plan 阶段**（步骤 1–13）是否 `done` 判定成败，步骤 9–13 仍 `pending` → `phase_pm_ui_plan=running` → `_run_result_icon` 返回 ❌。**断点状态正确，可继续第 9 步 `build.agent`。**
3. **Traceback**：`batch_log_enrich.enrich_detailed_log` 读详细日志时 `UnicodeDecodeError: byte 0x88`。根因：两终端 **同一分钟** 启动批次，共用 `2026-07-15_12-03-TEST-0714详细日志.md`（`make_batch_stamp` 只精确到分钟），并发 `open("w")` + tee 交错写入 → UTF-8 损坏。

## 根因链

| 层级 | 说明 |
|------|------|
| 日志命名 | `batch_tag.make_batch_stamp()` → `%Y-%m-%d_%H-%M`，同分钟必撞车 |
| 后处理 | `enrich_detailed_log` 用 `read_text(encoding="utf-8")` 严格解码，损坏即崩 |
| 单步语义 | `pipeline._run_result_icon` 不看「本次请求的步骤是否成功」，只看宏观 phase |

## 修复（已合入 h5-shell-pipeline）

1. **`scripts/batch/batch_tag.py`**：`make_batch_stamp` 改为 `%Y-%m-%d_%H-%M-%S-{pid}`，每进程独占日志/报告文件名。
2. **`scripts/batch/batch_log_enrich.py`**：读日志改为 `read_bytes().decode("utf-8", errors="replace")`，后处理不再因偶发损坏拖垮 CLI。
3. **import 收敛**：`cli.py` / `orchestrator.py` 统一从 `batch_tag` 引 `make_batch_stamp`。
4. **测试**：`scripts/batch/tests/test_batch_stamp.py`。

修复后文件名示例：`2026-07-15_12-03-43-52891-TEST-0714详细日志.md`。

## 操作约定

| 场景 | 建议 |
|------|------|
| 两终端各跑一个项目 | ✅ 修复后安全；日志各自独立 |
| 同一终端开两个 `./run.sh` | ❌ 仍抢同一 Cursor Agent，属资源竞争 |
| 单步跑完见 ❌ | 看 `.build-state.json` 对应 `steps.*`；继续下一步即可 |

## 关联步骤

- Dawnii / Seriyy：`preview.tabs` ✅ → 待 `build.agent`（步骤 9）
- 相关 gate：[[_cross/h5-shell-pipeline-preview-tabs与fidelity-gate-20260714]]

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Dawnii]] · [[1_项目/h5-shell-pipeline/_sessions/索引-Seriyy]]
- 日志体系对照：[[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-log-dual-layer-20260703]]
