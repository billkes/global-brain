# cursor-ios-batch：Phase 6 协议链接改为软提示

> 2026-07-02 · `a_side_checks.py` + `pipeline.py`

## 行为

- `audit_legal_urls.py` 失败 → **不阻断** Phase 6；写入 `phase6_legal_pending=1`、`phase6_legal_notes`
- 其余 A 面 audit 仍 hard fail
- 批次结束打印「协议链接待补」+ 指向 `docs/commands/协议链接命令.md`
- 全流程完成且仅协议待补 → ⚠️ 不计入 `failed_tasks`

## 续跑

Inkloo 等 Phase 6 failed 的包：`./run.sh --name Inkloo` 会从 Phase 6 重试。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
