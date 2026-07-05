# cursor-ios-batch 批次准备 pick-theme — 20260702

## 流程（定稿）

```
feishu sync-theme list-available
→ task pick-theme --theme-code B0xxxx
→ 人审名称 → rename-row
→ 手填 协议风格 / 隐私文件 / 仓库地址
→ task fill → audit → ready → run.sh
```

**顺序**：先可用主题 → 再生成名称（禁止产A 反查主题、禁止 43-analysis）。

## 主题可用性

飞书三张主题库：使用人为空 且（使用状态为空 **或** `待使用`）。主题库1/2/3 状态列名分别为 `是否重复` / `文本` / `使用状态`（`feishu.yaml`）。

## 名称池

- 每主题 10 组候选（主名 + 全称 + 首个商品Code + productFlow）
- sidecar：`task.csv.name-pools.json`（gitignore）
- 审核拒绝：`task rename-row --row N`（仅改名三列）
- 去重：产A 准备工作表在线总库（非 contentpack-registry）

## task fill 与手填列

`协议风格` / `隐私文件` / `仓库地址` **手填**；`task fill` 使用 `allow_pending_manual_fields=True`，不因这三列空而退出。`audit` / `ready` 仍要求齐全。

**禁止** `task fill --force` 重抽整批四维（多样性重试已去掉 attempt>1 的 force）。

## 模块

| 模块 | 作用 |
|------|------|
| `feishu_theme_sync.py` | 在线主题库拉取、可用/已绑定索引 |
| `task_feishu_sync.py` | sync-feishu、audit 飞书对齐 |
| `task_pick_theme.py` + `name_*.py` | pick-theme / rename-row |
| `cib-批次准备.mdc` | Agent 规则 |

## 验证

Folioo 试跑已验收满意后移除；批次仍为 9 包（87-0701-0703）。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
