# V3 移除 audit 阶段 + prep 主题相似度 · 20260709

> 批次 `87-0703-0705` 流水线演进；跨包，非单 App 会话。

## 背景

- 活跃 6 包：Prepoo · Mockoo · Temioo · Teavoo（`tool_flutter`）；Hathoo · Quiloo（`h5_flutter_shell`）
- 已完成并从 task.csv 移除：Naiioo、Stoioo
- Hathoo：`Redux` + `MVP`；Quiloo：`SetState` + `MVC`（批内维度去重）

## 变更摘要

### 1. V3 主流水线去掉 audit.*

| 项 | 前 | 后 |
|----|----|-----|
| 步骤数 | 15（含 audit.init … audit.git） | **10**（至 `git.dev`） |
| 完成判定 | `phase_auditor` done | **`phase_programmer` done** |
| Agent 调用 | build.agent ×1 | 不变 |
| 计划交付物 | 含 `审计计划.md` | **已移除** |

删除模块：`static_auditor.py`、`audit_checks.py`、`a_side_checks.py`、`scripts/a_side/audit_*.py`、`run_audit_signals.py`；配置项 `static_auditor` / `STATIC_AUDITOR`。

H5 校验保留在 **`h5_bundle_gate.py`** 等 batch 内 `verify_h5_*()`，不再维护独立 CLI 审计脚本。

### 2. 主题相似度前移到 prep

- **从** `plan.gate` / 运行时 registry 探测  
- **到** `task audit` / `task ready` / `batch_firewall.validate_batch_firewall`
- 仅对比 **历史 registry**，不做批内 Hathoo/Quiloo 互撞（避免误杀）

### 3. 状态迁移修复

`_migrate_legacy_step_keys` 曾 `pop("dev.pubget")` / `pop("dev.analyze")`，与 canonical step id 相同导致步骤状态丢失 → 已修正。

## 当前 V3 步骤（10）

```
prepare.context → skill.design → skill.adapt → lock.dimensions → build.agent
→ plan.gate → git.plan → dev.pubget → dev.analyze → git.dev
```

## 测试

短测通过：`test_pipeline_single_agent`、`test_pipeline_gates`、`test_registry_append`、`test_pipeline_flow`、`test_state` 等（30+）。

## 关联 commit（A-Crush 本地）

1. prep 相似度前移（registry / task_audit / firewall）
2. 移除 audit 与 a_side 审计残留
3. task.csv + registry backup 更新

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/索引-V3-skill单Agent]]
- [[2_领域/cursor-ios-batch-流水线/V3-移除audit与prep相似度-pitfalls-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
