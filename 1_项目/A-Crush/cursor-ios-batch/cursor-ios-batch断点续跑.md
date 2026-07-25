# cursor-ios-batch 断点续跑

## 入口

- **`./run.sh`**：纯菜单，不接受任何参数。
- 菜单顺序：任务批次 → 执行范围 → 输出方式（新建 / 断点续跑）→ 续跑方式（断点继续 / 强制重头）。

## 机制

- 断点状态：各包 workspace 下 `.build-state.json`（**10 个 Phase**：`phase1` … `phase10`）。
- 续跑目录：`output/{日期}-{序号}-{批次名}/`，菜单列出同批次已有目录。
- **全流程已完成**（Phase 10 done）：orchestrator **整包跳过**。
- Phase 未完成或 `failed`：pipeline 从对应 Phase 重试。
- 强制重头：`cfg.force_rerun=True`，重置 `.build-state.json`。
- **编号迁移**：2026-06 前旧断点若仅有 9 个 Phase，且 `phase8`=录屏、`phase9`=配图，续跑前请 **`--force` 重置**（现 phase8=demo_mock，phase9=录屏，phase10=配图）。

## 完成判定

| 图标 | 含义 |
|------|------|
| ✅ | Phase 10 成品配图 done（tool 包且 Phase 4 过则 Phase 8 demo_mock 亦 done；自审无 warn） |
| ⚠️ | Phase 7 测通但 Phase 8/9/10 未完成 / 自审 warn / 仅体检通过 |
| 🟡 / ❌ | 更早阶段未完成 |

工具包 **Phase 4–9 不换图**；占位仅在 Phase 3 写入，**Phase 10 Agent** 或单独 `generate-assets` 生成成品 PNG。

**Phase 8 demo_mock**（tool_flutter）：自动写入 `demo_mock/`；状态字段 `phase8`。

## 单独跑 Phase 10 配图（Cursor 多任务）

每包开一个 Agent，工作目录为 Flutter 项目根：

```bash
python3 -m batch generate-assets output/{批次}/{App}-Flutter/{App}
# 或
python3 scripts/generate_image_prompts.py output/{批次}/Knitio-Flutter/Knitio ...
```

## Agent 运行进度（2026-07-01）

- **实时输出**：`cursor_runner` 将 CLI stdout **tee 到终端 + `{App}/.agent-last-run.log`**；开始时打印 `tail -f` 路径。
- **心跳**：默认每 60s 打印 `Agent 仍在运行 · 第 k/n 次 · 已 M 分钟`（`CURSOR_AGENT_HEARTBEAT_SEC=0` 关闭）。
- **文案**：日志里 `Connection lost` = **CLI 内建重连**（Cursor 云端）；进程未退出仍在跑。脚本外层重试仅在 **CLI 已退出且日志含连接异常** 时出现。
- **配置**：`config.env` → `CURSOR_AGENT_STREAM=1`（默认）、`CURSOR_AGENT_HEARTBEAT_SEC=60`。
- **并行**：多包同时 `run.sh` 易触发云端断连；Agent 重 Phase 建议串行。

## 自动化

脚本/CI 用 `python3 -m batch --task ...`，不经过 `./run.sh`；续跑需自行传入已有 output（当前 CLI 未暴露 `--output`，仅 `./run.sh` 菜单支持）。

## Phase 6 done 后 orchestrator 跳过 — 已移除（2026-07-01）

原「Phase 6 done 整包跳过」已改为 **仅 Phase 10 done 跳过**。Phase 7 failed 可直接断点续跑，**无需**手改 `phase6→failed`。

人工补完步骤仍适用于 Agent 完全失败时：

| 步骤 | 动作 | 产出 |
|------|------|------|
| Phase 7 | 修 lib/test → `flutter test` 全绿 → 写 `test/tester-report.md`（`Remaining failures: None.`） | gate：`batch/phase7_report_gate.py` |
| Phase 8 | 已有 `demo_mock/` 则标记 done | manifest |
| Phase 9 | 写 `ROUTE_DEMO_PLAN.md` | 录屏路线稿 |
| Phase 10 | 按 `image_prompts.md` 写入成品 PNG（GenerateImage / `generate-assets`） | 覆盖占位图 |
| 收尾 | 更新 `.build-state.json`：`phase7`~`phase10` = `done`，删 `phase7_failure_reason` | 流水线 ✅ |

**案例**：Runioy（2026-07-01）Agent Phase 7 断连 → 39/39 tests + 6 PNG + 手动改 `.build-state.json`；索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260701-A面索引.md`。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
