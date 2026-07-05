# cursor-ios-batch Pipeline V3 — 4 Agent

## 概要

V3 将 V2 四角色（PM → UI → Programmer → Tester）重构为 **4 个 Agent 阶段**，默认用于新批次；旧包（Nailoo / Ordiio / Swaioo）不改动，可用 `--legacy-pipeline` 回退 V2。

| # | Agent | 产出 |
|---|-------|------|
| 1 | PM+UI+Plan | `功能文档.md` · **`视觉蓝图.md`（V2 深度模板）** · 登记/视觉锁 JSON · **`产包计划.md`** · **`审计计划.md`** · **`资源计划.md`** |
| 2 | Programmer | `lib/**` + 占位 assets；`pub get` + `analyze` gate（≤5 轮修复） |
| 3 | Auditor | 12 项 checklist（iron-1..4 + audit-5..12）；`audit-report.md`；尾部 `analyze` ≤5 轮；**不跑 flutter test** |
| 4 | Assets | 真 PNG 替换占位；删未引用磁盘资源 |

## 状态键

- `phase_pm_ui_plan` · `phase_programmer` · `phase_auditor` · `phase_assets`
- 兼容：`phase_pm`+`phase_ui` done → plan done；`phase_tester` done → auditor done；auditor done 且无 assets 键 → assets 视为 done

## CLI

```bash
./run.sh --name Paiooi              # V3 默认
./run.sh --legacy-pipeline          # V2 PM/UI/Programmer/Tester
./run.sh --skip-assets              # Auditor 完成后即全流程
./run.sh --force --name Paiooi      # 重置断点
```

环境变量：`LEGACY_PIPELINE=1` · `SKIP_ASSETS=1` · `MAX_ANALYZE_FIX_ROUNDS=5`

## 审计哲学

- **硬骨** `AUDIT_CHECKS`（iron-1..4 + audit-5..12）— batch 固定，Auditor 必跑
- **软肉** `审计计划.md` 中 Agent 写的 `audit-extra-*`（≥3 项）— 从 PM+UI 场景衍生
- `checks_for_workspace()` = 硬骨 + 软肉；`_phase_auditor` 按合并列表逐条执行
- `scripts/a_side/audit_*.py` 仅作 **信号**，不是 Python 硬门禁

## 产包计划 vs 功能文档

- **功能文档.md**：产品规格 + **Data Contract / Boundary / Routing**（豆包结构化契约）
- **产包计划.md**：程序员 **产包工序**（§1 目录 → §2 分层 → **§3 Final Gate**（仅最后 analyze 0 error，`max_analyze_fix_rounds` 默认 5）→ §4 iOS → §5 增量依赖）；**禁止每步验收点**
- **禁止**在产包计划重复锁定 flutter/dart SDK（pubspec / 批次已锁）

## 代码入口

- `scripts/batch/pipeline.py` — V3 `run()` 分支
- `scripts/batch/state.py` — 阶段常量 + 旧键兼容
- `prompts/flutter/phase_pm_ui_plan.txt` · `phase_auditor.txt` · `phase_assets.txt`
- `scripts/batch/audit_checks.py` — 12 项定义

## 视觉蓝图 V2（2026-07-05）

Plan gate 强制深度章节（Gold Sample：**Nailoo**；模板：`2_领域/cursor-ios-batch-流水线/cursor-ios-batch-视觉蓝图深度模板-v2.md`）：

Overlay & Feedback · Confirmation Dialog Inventory · Export Card Composition · List Row Anatomy · Detail Page Pattern · Modal Interior Spec · Form & Input Canon · Tag & Filter Chip Canon · IAP Store Layout Canon · Shared Component Whitelist（含 height/token）。

`本包视觉锁.json` 扩展：`overlayTokens` · `exportCards` · `listRowSpec` · `chipSpec` · `formFieldSpec`。

Programmer：**先** whitelist 组件 **再** per-screen；Export 单 builder WYSIWYG（`Flutter-widget-rasterize-export.md`）。

## 踩坑

- Auditor 尾部 analyze 必须用 `_execute_analyze_gate`，不能复用 `_run_programmer_analyze_gate`（会改写 programmer 状态）
- 新批次测试用 V3；需 V2 Tester 行为时显式 `--legacy-pipeline`
- V3 合并 Agent 易产出「有章节名无深度」蓝图（Paiooi ~284 行）→ gate 会拒；对标 Nailoo ~517 行

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
