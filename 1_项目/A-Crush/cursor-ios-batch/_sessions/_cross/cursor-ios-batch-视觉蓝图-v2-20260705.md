# cursor-ios-batch 视觉蓝图 V2 深度 gate（2026-07-05）

## 交付

| 项 | 状态 | 路径 |
|----|------|------|
| 深度模板 doc | ✅ | `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-视觉蓝图深度模板-v2.md` |
| Plan prompt | ✅ | `prompts/flutter/phase_pm_ui_plan.txt` |
| Legacy designer prompt | ✅ | `prompts/flutter/phase2_designer.txt` |
| Programmer prompt | ✅ | `prompts/flutter/phase_programmer.txt` |
| Plan gate | ✅ | `scripts/batch/pipeline_gates.py` `_verify_visual_blueprint_depth` + 视觉锁 V2 键 |
| 测试 fixture | ✅ | `tests/pipeline_fixtures.py` `minimal_v2_visual_*` |
| Pipeline V3 文档 | ✅ | `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-pipeline-v3-4agent.md` |

## 强制章节（10）

Overlay & Feedback · Confirmation Dialog Inventory · Export Card Composition · List Row Anatomy · Detail Page Pattern · Modal Interior Spec · Form & Input Canon · Tag & Filter Chip Canon · IAP Store Layout Canon · Shared Component Whitelist（含 height/token）。

## 视觉锁 V2 键

`overlayTokens` · `exportCards` · `listRowSpec` · `chipSpec` · `formFieldSpec.hintUsesSameToken`

## Gold / 反例

- **Gold**：Nailoo `视觉蓝图.md` ~517 行
- **反例**：Paiooi V3 首跑 ~284 行（有章节名过薄）— 新包 Plan gate 会拒

## 已产包

Paiooi / Nailoo 等 **已完成** workspace **不**自动重跑 Plan；新包 Prepoo+ 生效。

## 审计

`phase_pm_ui_plan` 引导 ≥1 visual audit-extra：export-wysiwyg · gemstore-layout · chip-contrast · form-typography

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
