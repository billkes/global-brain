# h5-shell-pipeline — TEST-0714 批次命名（Dawnii · Seriyy）

> **日期**：2026-07-15  
> **批次**：TEST-0714  
> **仓库**：`h5-shell-pipeline`  
> **状态**：批前就绪（`task-ready` 已通过，尚未产包）

## 背景

依据设计 brief 新增两行 task.csv：

| 设计文档 | 中文主题 | 赛道 |
|----------|----------|------|
| `output/重生之每日完美.md` | 重生之每日完美 | 效率工具 |
| `output/「收藏匣」—— 完整设计方案.md` | 收藏匣 | 休闲生活 |

Bridge 七维 + Kit 八维 + productFlow 已 fill；registry ledger 已登记 combo hash。

## 命名迭代

| 轮次 | Dawnii 侧 | Seriyy 侧 | 问题 |
|------|-----------|-----------|------|
| 1 | Relioo | Curioo | `oo` 后缀过多，与 Teavoo/Rolioo/Buildioo 同族 |
| 2 | Relroi | Stajoi | 仅换 `roi/joi`，仍在 io 音韵家族 |
| 3 | **Dawnii** | **Seriyy** | 采用 `ii` / `ii+yy`，与 io/oo 批次拉开 |

### 规则约束（`name_rules.py`）

主名须 6 字母人造词，且含 **oo/yy/uu/ii** 或 **oio/ioi/goi/joi/roi** 之一。  
Agent 默认 prompt（`name_generator.py`）偏向 oo/io，手动命名时应**跨音韵家族**选名，而非在同一家族内换字母。

### 商品 Code

| 包 | 最终 Code | 说明 |
|----|-----------|------|
| Dawnii | **Dawn00** | `Loop00` 在产 A 总库已占用 |
| Seriyy | Stash00 | — |

## 最终 task.csv 快照

| 应用主名称 | 全称 | 商品Code | 主题编号 |
|-----------|------|----------|----------|
| Dawnii | Dawnii - Crisp & Reset | Dawn00 | B0715-01 |
| Seriyy | Seriyy - Glow & Keep | Stash00 | B0715-02 |

- 壳型：`h5_swift_shell`
- Bridge 七维：两包已差异化锁定
- 产包：`./run.sh --name Dawnii` / `./run.sh --name Seriyy`

## 改动文件

- `task.csv`
- `data/registry/h5-kit-combo-ledger.json`
- `data/registry/h5-shell-combo-ledger.json`
- `data/registry/interaction-topology-ledger.json`

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Dawnii]] · [[1_项目/h5-shell-pipeline/_sessions/索引-Seriyy]]
- 命名规则：[[2_领域/cursor-ios-batch-流水线/h5-shell-动态命名规则v2-pitfalls-20260713]]
