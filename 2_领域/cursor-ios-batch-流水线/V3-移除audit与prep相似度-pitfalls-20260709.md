# V3 移除 audit + prep 相似度 · pitfalls（20260709）

> 跨项目共性；V3 主流水线不再含 Auditor 阶段。

## 1. 勿在 plan.gate 做 registry 相似度

**现象**：Hathoo/Quiloo 等同批 H5 被批内 Jaccard 误杀。  
**修复**：相似度仅在 **prep**（`task_audit.audit_task_registry_similarity` / `batch_firewall`）对 **历史 registry** 校验；运行时 `plan.gate` 只做产物完整性 + 登记 append。

## 2. steps 迁移勿 pop canonical id

**现象**：`set_step(dev.pubget, done)` 后下一步读回 pending。  
**根因**：`_migrate_legacy_step_keys` 清理 legacy 别名时 pop 了与 `PUBGET="dev.pubget"` 同名的 key。  
**修复**：只 pop 已废弃别名（如 `dev.git`），勿 pop 当前 V3 step id。

## 3. 完成态看 Programmer 不看 Auditor

**现象**：Orchestrator / report 仍显示「Auditor 未完成」。  
**修复**：V3 `final_phase_for_version` → `phase_programmer`；移除 `static_auditor` 与 `phase_auditor` git 提交模板。

## 4. H5 校验在 batch gate，不在 a_side CLI

**现象**：文档仍写 `audit_h5_legal_ui.py PASS`。  
**事实**：a_side 审计脚本已删；用 `verify_h5_legal_ui()` / `h5_bundle_gate` 软校验；cursor_rules 自检改为函数名。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-v3-移除audit与prep相似度-20260709]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
