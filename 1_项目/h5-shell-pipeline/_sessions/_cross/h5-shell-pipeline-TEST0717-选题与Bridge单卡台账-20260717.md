# TEST-0717 — 选题漏斗 · 双包台账 · Bridge 七维「一模一样」

> 日期：2026-07-17  
> 批次：`TEST-0717` · 仓库：`h5-shell-pipeline`  
> 活跃包：Peopio · Yeario（`h5_swift_shell`）

## 背景

参考 `output/` 既有包（Dawnii / Letioo / Meowio / Rolioo / Seriyy / Teavoo）的创意差异，做新一批选题与批前 `task.csv` 准备。

## 诉求与完成摘要

| 主题 | 结果 |
|------|------|
| 多轮 idea（工具 / 益智 / 善意 / 非游戏） | ✅ 多批 10+ 一句话 idea；深挖「光路实验室」；选定非游戏「每日灵魂提问」 |
| 光路实验室 brief + 预览 | ✅ `output/「光路实验室」—— *`（未入 task，探索向） |
| 人际小档案 → Peopio | ✅ 台账行 1；brief/预览进 `output/Peopio-Swift/` |
| 每日灵魂提问 → Yeario | ✅ 由「每日一问日记」更名；台账行 2；brief/预览进 `output/Yeario-Swift/` |
| Bridge 七维两行相同 | ⚠️ **Swift 壳牌池每维仅 1 卡，必然相同**；差异落 Kit 十一维 |
| Yeario Kit 与 Peopio 撞车 | ✅ 手工拉开 11 维 + 协议风格/隐私号；`task validate` 通过 |

## 台账要点（TEST-0717）

| App | 主题 | 商品码 | 主题号 | 架构 | 拓扑 |
|-----|------|--------|--------|------|------|
| Peopio | 人际小档案 / 见面速览备忘 | （台账） | B0717-01 | Provider + MVP | T4_wizard |
| Yeario | 每日灵魂提问 / Soul & Ask | Yearn00 | B0717-02 | GetX + MVVM | T8_reminder_ring |

流程：`task-add` → `compose-theme` → 手填身份列 → Bridge/Kit/topology；Yeario Bridge 曾因 ledger 哈希冲突抽牌失败，改为复用 Peopio Bridge 七维并登记。

## 关键结论：Bridge 同 ≠ 台账漏填

`h5_swift_shell` 的 Bridge 七维牌池为 **singleton**（每维 1 张）。批内多行 Swift 壳：

- Bridge 七维 **必须相同**（勿强行造假维）
- 批内差异应落在：**Kit 十一维**、架构四维、命名/编程风格、`interactionTopology`、协议风格/隐私文件号

Yeario 拉开后 Kit 与 Peopio **0 维相同**（BEM / module-iife / observable-signals / single-page-panels 等）。

共性 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-swift-bridge七维单卡池-pitfalls-20260717]]

## 产物路径

| 产物 | 路径 |
|------|------|
| 光路实验室 | `output/「光路实验室」—— 完整设计方案.md` · `…玩法快速验证预览.html` |
| Peopio | `output/Peopio-Swift/Peopio/「人际小档案」—— *` |
| Yeario | `output/Yeario-Swift/Yeario/「每日灵魂提问」—— *` |

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 包：[[索引-Peopio]] · [[索引-Yeario]]
