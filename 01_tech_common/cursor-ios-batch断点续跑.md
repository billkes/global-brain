# cursor-ios-batch 断点续跑

## 入口

- **`./run.sh`**：纯菜单，不接受任何参数。
- 菜单顺序：任务批次 → 执行范围 → 输出方式（新建 / 断点续跑）→ 续跑方式（断点继续 / 强制重头）。

## 机制

- 断点状态：各包 workspace 下 `.build-state.json`。
- 续跑目录：`output/{日期}-{序号}-{批次名}/`，菜单列出同批次已有目录。
- Phase 6 已完成：orchestrator 整包跳过。
- Phase 未完成或 `failed`：pipeline 从对应 Phase 重试。
- 强制重头：`cfg.force_rerun=True`，重置 `.build-state.json`。

## 自动化

脚本/CI 用 `python3 -m batch --task ...`，不经过 `./run.sh`；续跑需自行传入已有 output（当前 CLI 未暴露 `--output`，仅 `./run.sh` 菜单支持）。
