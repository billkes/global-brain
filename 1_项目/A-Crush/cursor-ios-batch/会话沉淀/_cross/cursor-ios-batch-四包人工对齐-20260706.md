# cursor-ios-batch · 四包人工对齐清单（2026-07-06）

> **方式**：不走 `./run.sh` / `python3 -m batch` 流水线，由 Agent 按最新 V3 标准逐包手工补齐。  
> **验收基线**：`prompts/flutter/phase_pm_ui_plan.txt` + `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-视觉蓝图深度模板-v2.md` + `scripts/batch/pipeline_gates.py`（仅作对照，不跑脚本 gate）。

## 目标包

| 包 | 全称 | 差距评估 | 优先级 |
|----|------|----------|--------|
| Paiooi | Paiooi - Calm & Gauge | 小（V3 产包，缺 V2 章节/视觉锁键） | P0 模板 |
| Nailoo | Nailoo - Shade & Bloom | 大（缺三件套；phase7 600s 超时） | P1 |
| Ordiio | Ordiio - Space & Order | 大（缺三件套；placeholder 资产 8/12） | P2 |
| Swaioo | Swaioo - Rhythm & Flow | 小（V2 已补） | P3 |

## 文档七件套对照

| 文件 | Paiooi | Nailoo | Ordiio | Swaioo |
|------|--------|--------|--------|--------|
| 功能文档.md | ✅ | ✅ | ✅ | ✅ |
| 视觉蓝图.md | ✅ V2 | ✅ V2 | ✅ V2 | ✅ V2 |
| 本包视觉锁.json | ✅ V2 | ✅ V2 | ✅ V2 | ✅ V2 |
| 产包计划.md | ✅ | ✅ | ✅ | ✅ |
| 审计计划.md | ✅ | ✅ | ✅ | ✅ |
| 资源计划.md | ✅ | ✅ | ✅ | ✅ |
| 默认内容列表.json | ✅ | ✅ | ✅ | ✅ |

## 视觉蓝图 V2 强制章节（10）

- [ ] Overlay & Feedback Specs（表格 ≥2 数据行）
- [ ] Confirmation Dialog Inventory（每 confirm 一行）
- [ ] Export Card Composition（Layer stack + 条数 ≥ 功能文档 Export 节）
- [ ] List Row Anatomy
- [ ] Detail Page Pattern
- [ ] Modal Interior Spec
- [ ] Form & Input Canon（hintStyle 与 style 同 token）
- [ ] Tag & Filter Chip Canon（WCAG ≥4.5:1）
- [ ] IAP Store Layout Canon（非 plain ListView）
- [ ] Shared Component Whitelist（含 height/padding/radius/token 列）

## 本包视觉锁.json V2 键（5）

- [ ] overlayTokens（非空 object）
- [ ] exportCards（非空 array）
- [ ] listRowSpec
- [ ] chipSpec
- [ ] formFieldSpec.hintUsesSameToken: true

## 代码/测试对齐项

- [ ] iron-1..4 架构/命名/人设
- [ ] audit-5..12 法律/权限/IAP/Dialog/Shell/Audio/Assets
- [ ] audit-extra ≥3（≥1 视觉类：export-wysiwyg / gemstore-layout / chip-contrast / form-typography）
- [ ] Phase 7 flow-only：`test/flows/main_tool_flow_test.dart` 通过且无 600s 超时
- [ ] `flutter analyze` 0 errors

## 执行顺序

1. **Paiooi** — 补 V2 文档 + 视觉锁 → 定为模板  
2. **Nailoo** — 三件套 + V2 + 修 phase7 超时  
3. **Ordiio** — 三件套 + V2 + placeholder 资产  
4. **Swaioo** — 三件套 + V2 + Data Contract + flow test ✅  
5. ✅ 四包横向回归（见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包横向回归-20260706]]）

## 进度

| 包 | 文档 V2 | 视觉锁 V2 | 三件套 | 代码/测试 | 状态 |
|----|---------|-----------|--------|-----------|------|
| Paiooi | ✅ | ✅ | ✅ | audit 20/20 PASS | ✅ 文档对齐完成 |
| Nailoo | ✅ | ✅ | ✅ | flow test ✅（需 pub get） | ✅ 文档对齐完成 |
| Ordiio | ✅ | ✅ | ✅ | flow test ✅ | ✅ 文档对齐完成 |
| Swaioo | ✅ | ✅ | ✅ | flow test ✅ ~4s；PM+UI+Plan ✅ | ✅ 文档对齐完成 |

横向回归详见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包横向回归-20260706]]。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-四包B面批次]]
- 规范：[[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-视觉蓝图深度模板-v2]]
- 模板包：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
