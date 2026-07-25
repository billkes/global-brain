# 产包流水线：新旧对照（精简）

> **仅第二大脑保留**（2026-07-09 仓库 `docs/流水线新旧对照-精简.md` 已删）。见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-移除流水线新旧对照文档-20260709]]。

**一句话**：新流水线 = 脚本打底 + **一次 Agent 写包** + 脚本验收；**不再跑审计阶段**。

**默认**：V3（新） · **旧版**：`--legacy-pipeline`（V2 四角色）

## 一眼对比

| | 旧 | **新 V3** |
|--|-----|-----------|
| Agent | 多角色多次 | **1 次** build.agent |
| 步骤 | 长、含审计 | **~10 步** 至 git.dev |
| 设计 | 现编 | ui-ux-pro-max + skill.adapt |
| 撞题 | 产包中途 | **prep** task audit |
| 完成 | 审计/Tester | **analyze + git 代码** |

## 新流水线 10 步

```
prepare.context → skill.design → skill.adapt → lock.dimensions → build.agent
→ plan.gate → git.plan → dev.pubget → dev.analyze → git.dev
```

H5 另有 `native.check`，无 `audit.*`。

## 三点差异

1. Agent 一次写计划+实现  
2. 无审计阶段 / 审计计划  
3. 相似度 prep 前置  

## 手动测

- task.csv 不必改  
- 先 `task audit` / `task ready`  
- `./run.sh` → 产包模式（步骤/续跑/强制从头）  
- 图资源：占位产包中 + 批次后自动渲染（无菜单开关）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/索引-V3-skill单Agent]]
- [[2_领域/cursor-ios-batch-流水线/V3-移除audit与prep相似度-pitfalls-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-移除流水线新旧对照文档-20260709]]
