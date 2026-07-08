# 商品 Code 撞车与 rename-row 误换整行 · pitfalls

> **适用**：cursor-ios-batch `task.csv` 准备阶段 · 批次 87-0703-0705 及后续  
> **触发**：产 A 总库 `首个商品Code` 冲突；Agent/人工混淆「换 Code」与「换名」

## 现象

- 用户指出某包 `首个商品Code`（如 `Stage00`）与产 A 总库重复。
- `task audit --skip-feishu` 仍通过（批内唯一，但不查飞书）。
- 误跑 `rename-row` 后整行主名/全称/Code/仓库全变，偏离「只改 IAP 前缀」意图。

## 根因

| 层级 | 说明 |
|------|------|
| 校验缺口 | `audit --skip-feishu` 不跑 `validate_batch_against_registry` |
| 命令语义 | `rename-row` = 候选池前进，改 **三列**（主名/全称/Code），不是单改 Code |
| 换名残留 | 旧实现不更新 `仓库地址`、`deck-combo-ledger.app`（2026-07-08 已补） |

## 正确做法

### 仅换商品 Code

1. 手改 `task.csv` 该行 `首个商品Code`（须符合 `name_rules` 格式 + 产 A 唯一）。
2. 若有 sidecar：改 `task.csv.name-pools.json` 对应主题下该主名候选的 `product_code`。
3. **不要** `rename-row`。
4. 跑 `batch task audit`（在线）或 `batch task ready`。

### 整行换名（审核拒名）

```bash
python3 -m batch task rename-row --name <App>
```

换名后检查：`仓库地址` 含新主名、`deck-combo-ledger` 的 `app` 已同步（2026-07-08 起自动）。

## 选型提示（Stoioo 案例）

- `Stage00` 撞产 A → 可改 `Scene00`（对齐 B 面 Scene）、`Timer00`（计时节点）、`Script00`（剧本）。
- 优先与 **全称 B 面词** 或 **核心场景** 对齐，且批内 + 产 A 双唯一。

## 导航

- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-Stoioo商品Code撞车与换名误操作-20260708]]
- [[cursor-ios-batch-批次准备pick-theme-20260702]]
- [[副标题A面词批内去重-pitfalls-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
