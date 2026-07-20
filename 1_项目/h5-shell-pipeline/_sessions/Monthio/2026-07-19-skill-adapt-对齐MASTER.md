# Monthio · skill.adapt 对齐 MASTER（禁止二次选色）

## 现象

技能仓库 `MASTER.md`（浅色 navy `#1E3A5F` + 金 `#A16207` + Outfit）好看；流水线落地丑（暗色 Bauhaus + Playfair）。

## 根因

`skill.design` 已写入 MASTER，但 `skill.adapt` 再跑一次 `pick_candidate`，常选到另一候选（c3）。`persist_design_system` 因 MASTER 已存在被 skip，于是：

- MASTER 仍是 c1
- `design-brief` / `selected-candidate` / `token-impl-block` / `kit-skeleton` 变成 c3

Agent 拿到矛盾指令，跟了具体 token → 丑。

## 修复

- `candidate_aligned_to_master()`：按 MASTER 色板匹配候选并覆盖视觉字段
- `run_skill_adapt_step`：**不再** `pick_candidate`，**不再** re-persist MASTER
- Monthio 已重生 adapt 产物：c1 / `#1E3A5F` / Outfit

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Monthio]]
- 续篇：[[Monthio/h5-shell-pipeline-Monthio-视觉落地与MASTER-token桥接-20260720]]
