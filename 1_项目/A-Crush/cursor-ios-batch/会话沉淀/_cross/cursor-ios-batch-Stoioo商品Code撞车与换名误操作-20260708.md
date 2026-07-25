# cursor-ios-batch · Stoioo 商品 Code 撞车与换名误操作（2026-07-08）

> **批次**：87-0703-0705（8 包）  
> **包**：Stoioo（A00008）  
> **现象**：`首个商品Code` `Stage00` 与飞书产 A 总库撞车；Agent 误用 `rename-row` 整行换成 Eniioo。  
> **结论**：仅改商品 Code `Stage00` → `Scene00`，主名/全称/仓库保持 Stoioo；`rename-row` 补强仓库与 ledger 同步。

## 问题演进

| 阶段 | 处置 | 结果 |
|------|------|------|
| 1 | 用户指出 `Stage00` 重复（产 A 总库） | 批内仅 Stoioo 一行，跨库撞车 |
| 2 | Agent 误用 `rename-row` 前进候选 | 整行变为 Eniioo / Enigma00 |
| 3 | 再前进规避 A 面词 Neat 扎堆 | 进一步偏离用户意图 |
| 4 | 用户纠正：只改商品 Code | 恢复 Stoioo，`Stage00` → `Scene00` |

## 根因

1. **产 A 撞车**：`Stage00` 已在飞书产 A 总库占用；`task audit --skip-feishu` 不查总库，本地 audit 通过不能代表可上架。
2. **误操作路径**：将「商品 Code 撞车」当成「整行换名」处理；`rename-row` 会改主名/全称/Code 三列，**不适用于仅换 IAP 前缀**。
3. **残留问题（已顺带修）**：Zenioo→Hathoo 换名后仓库仍指向 `Zenioo-Flutter.git`；`rename-row` 原先不更新 `仓库地址` 与 `deck-combo-ledger`。

## 正确处置（台账）

| 字段 | 修复后 |
|------|--------|
| 应用主名称 | `Stoioo` |
| 全称 | `Stoioo - Warm & Scene` |
| 首个商品Code | `Scene00`（对齐 B 面 Scene，规避 Stage00） |
| 仓库地址 | `.../Stoioo-Flutter.git` |

`task audit --skip-feishu` 已通过。飞书在线时须再跑 `batch task audit` 确认 `Scene00` 无产 A 冲突。

## 代码修复（已落地）

| 模块 | 改动 |
|------|------|
| `task_pick_theme.rename_row_in_csv` | 换名时 `_sync_git_url_on_rename`；`rename_app_in_ledger` 同步 deck-combo |
| `task_add.apply_git_urls` | URL 与主名不一致时按模板重写 |
| `deck_combo_ledger.rename_app_in_ledger` | 新 helper |

## Git 提交

| commit | 说明 |
|--------|------|
| `3f4fe6f` | rename-row 同步仓库 + ledger |
| `342d8e1` | 误换 Eniioo（已回滚） |
| `1a4de7c` | 恢复 Stoioo，仅 `Scene00` |

## 运维备忘

- **仅换商品 Code**：手改 `task.csv` 对应列 + 同步 sidecar 该主题候选里 Stoioo 条的 `product_code`；**不要**跑 `rename-row`。
- **整行换名**（审核拒主名/副标题）：`python3 -m batch task rename-row --name <App>`。
- **产 A 校验**：准备阶段默认 `batch task audit`（勿长期 `--skip-feishu`）。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- 共性 pitfall：[[2_领域/cursor-ios-batch-流水线/商品Code撞车与rename-row误换整行-pitfalls-20260708]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-副标题A面词批内去重-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
