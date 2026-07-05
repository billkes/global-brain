# cursor-ios-batch 准备阶段飞书约束 — 20260702

## 根因

准备阶段也由 Agent 执行，但此前无 CLI 约束，Agent 会读 `43-analysis/` 本地导出猜主题/产A，与飞书在线表 drift。

## 结论

| 动作 | 命令 |
|------|------|
| 可用主题 | `feishu sync-theme list-available` |
| 新包选题 | `task pick-theme` → `rename-row` |
| 在线同步 | `task sync-feishu`（已绑定行） |
| 探针 | `feishu prod-a check` · `feishu sync-theme check` |
| 校验 | `task audit` / `task ready` 默认在线对齐 |
| 禁止 | `43-analysis/` 作 prep 数据源；产A 反查主题 |

实现：`feishu_theme_sync.py` · `task_feishu_sync.py` · `theme_library.default_theme_library_dirs` 已去掉 43-analysis。

Rule：`.cursor/rules/cib-批次准备.mdc`  
Pick-theme 全流程：`2_领域/cursor-ios-batch-流水线/cursor-ios-batch-批次准备pick-theme-20260702.md`

## 主题可用性（20260702 晚）

飞书主题库未占用行的「使用状态」在线值为 **待使用**，不是空字符串。`is_theme_row_available` 已改为：使用人为空 且（状态为空 **或** 待使用）。已使用/有使用人仍排除。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
