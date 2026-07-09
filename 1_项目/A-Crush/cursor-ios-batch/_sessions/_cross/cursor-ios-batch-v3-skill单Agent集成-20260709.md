# cursor-ios-batch · V3 skill 运行时集成与单次 Build Agent

> 日期：2026-07-09  
> 范围：跨批次流水线（`_cross`）  
> 批次：87-0703-0705（Prepoo/Mockoo/Temioo/Teavoo + Naiioo/Stoioo/Hathoo/Quiloo）  
> Git：`669d9e3` … `e3a1f11`（5 commits on `billkes/release/2.0.0`）

## 背景

将 `ui-ux-pro-max-skill` 从「ABC 拆借注入 prompt/deck」升级为 **V3 流水线主设计源**；同时纠正 Agent 调用模型：**一个 Build Agent 角色、首跑一次 `run_agent`、断点仅用于中断续跑**（非首跑串行多次 Agent）。

## 架构（三阶段）

```text
A-Crush 产前事实 (prepare.context)
→ skill 生成设计候选 (skill.design)
→ adapter 选型落盘 (skill.adapt)
→ 锁维度 + 工程准备 (lock.dimensions)
→ build.agent（单次 cursor-agent：plan + impl + h5）
→ plan.gate → pubget/analyze → static audit
```

| 层 | 职责 |
|----|------|
| **Skill** | design system、candidates、MASTER、stack/pages、UX 反模式 |
| **A-Crush** | task.csv、registry、deck、component_kit、iron rules、gate、续跑状态 |
| **人工** | analyze 修、视觉精修、audit defer（目标 20min/包） |

## 关键实现

| 模块 | 路径 |
|------|------|
| skill 输入 | `scripts/batch/skill_context.py` |
| skill 客户端 | `scripts/batch/uupm_design_system.py` |
| 候选选型 | `scripts/batch/skill_adapt.py` |
| V3 步进 | `scripts/batch/pipeline_steps.py` |
| 执行器 | `scripts/batch/pipeline_v3_runner.py` |
| 统一 prompt | `prompts/flutter/phase_build_agent.txt` + `build_agent_phase()` |
| 人工 skill | workspace `.cursor/skills/ui-ux-pro-max` symlink |

**Skill 路径**：`uupm.skill_dir` / `UUPM_SKILL_DIR` / sibling `../ui-ux-pro-max-skill`；**不用** npm CLI。

## 单次 Build Agent（20260709 修正）

| 之前（错误实现） | 现在 |
|------------------|------|
| `agent.plan` → gate → `agent.impl` / `agent.shell` → `agent.h5` | 仅 **`build.agent`** 一步调用 `run_agent` |
| 首跑 2～3 次 Agent | 首跑 **1 次**；`resume=True` 续跑同一 step |

Legacy step id（`agent.plan` 等）在 CLI/续跑中映射到 `build.agent`；`.build-state.json` 迁移聚合旧 granular 状态。

## 测试

- 快速单测：`test_pipeline_single_agent` + `test_uupm_design_system` + gates → **28 passed**（~0.2s）
- 集成：`prepare.context → skill.adapt → lock.dimensions` 对 Prepoo/Stoioo 已通过（`SKIP_IMAGES=1`）
- **未 E2E**：完整 `build.agent` → analyze 真包跑通

## 10+20 预期 vs 现状

| 用户预期 | 现状 |
|----------|------|
| 流水线 10min + 人工 20min = 30min/包 | V3 lite：**单次 Agent 仍可能触顶 600s**；gate 紧、无 analyze 自动修、无 build/test/phase9 |
| 代码注释「10+20」 | 指「脚本打底 + 人工精修」，**非**整包 10 分钟 |

根因：单次 Agent scope 仍含 V2 深度文档 + 全量实现；非 skill 层慢。

## 清理（同会话 chore commit）

已删除：`data/uupm-source/`、`uupm_deck_sync.py`、`uupm_anti_patterns.py`、`uupm-designer-ext.json`、`43-analysis/`、旧 V2 phase prompt、`deck_picker`/`ui_schemes` 等。

**Supersede**：[[_sessions/_cross/cursor-ios-batch-uupm-abc-integration-20260707]] 中路径 A/B 运行时注入与本地快照同步已废弃；设计 intelligence 改走 sibling skill 仓库运行时。

## 提交记录

1. `feat(batch): V3 流水线接入 ui-ux-pro-max 并改为单次 Build Agent 调用`
2. `feat(batch): H5 原生壳 deck 与静态审计支持`
3. `feat(batch): 交互式步骤续跑与 CLI/日志编排增强`
4. `chore(batch): 清理废弃 uupm 快照、43-analysis 与旧 V2 prompt`
5. `chore(batch): 更新批次登记与 deck combo ledger`

## 待办

- [ ] 单包 E2E：`build.agent` → `plan.gate` → `analyze`（Prepoo / Stoioo 代表）
- [ ] 评估是否收紧 plan.gate 或模板化文档以逼近 10+20
- [ ] 可选：`phase9_asset_gate` 接回 V3 主流程

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/索引-V3-skill单Agent]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[2_领域/cursor-ios-batch-流水线/V3-skill运行时集成-pitfalls-20260709]]
- [[2_领域/UI-设计系统/MOC-UI-设计系统]]
