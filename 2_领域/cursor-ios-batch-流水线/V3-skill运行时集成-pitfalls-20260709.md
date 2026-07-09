# V3 skill 运行时集成 · pitfalls（20260709）

> 跨项目共性；源自 V3 接入 `ui-ux-pro-max-skill` 与单次 `build.agent` 改造。

## 1. 「一个 Build Agent」≠「一次 run_agent」

**现象**：以为 V3 已减 Agent 次数，首跑仍很慢。  
**根因**：曾实现为 `agent.plan` / `agent.impl` / `agent.h5` 多次 `run_agent`；角色合并了，调用未合并。  
**修复**：仅保留 step `build.agent`；legacy id 映射到同一步；中断后 `resume` 续跑同一步。

## 2. 10+20 不是整包 10 分钟

**现象**：预期流水线 10min + 人工 20min = 30min/包，实际远超。  
**根因**：代码注释 10+20 指 lite「脚本打底 + 人工精修」；单次 Agent 仍承担 V2 深度文档 + 全量实现；`agent_phase_timeout_sec=600` 是**每次**上限。  
**对策**：要逼近 KPI 需减 Agent scope（模板化文档、gate 瘦身、analyze 自动修 1 轮），非仅调 skill。

## 3. 勿再维护 uupm 本地快照

**现象**：`data/uupm-source/`、`uupm_deck_sync`、`uupm-designer-ext.json` 与 runtime skill 双源不一致。  
**修复**：已删除快照层；运行时只认 sibling `ui-ux-pro-max-skill`；workspace 仅 symlink 供人工 `@ui-ux-pro-max`。

## 4. skill 步骤不是 Agent

**现象**：误以为 `skill.design` 消耗 Agent 配额。  
**事实**：`prepare.context` / `skill.design` / `skill.adapt` / `lock.dimensions` 为本地 Python（秒级）。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/索引-V3-skill单Agent]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
