# Pawioo h5_shell 首跑复盘与重跑准备（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` 试点） |
| 首跑 | 2026-07-07 49m25s，4 阶段全流程 ✅ |
| 结论 | 新链路可用；Auditor 过重、Assets 空跑、H5 Gate 误报、图标未落地 |
| 后续 | 流水线 6 项修复 → 重置登记 → **按新流水线重跑** → 再人工改包反推脚本 |

## 首跑关键数据

- **P2**：Shell 6m + H5 Implementer 同阶段；Bridge 七维全命中
- **Auditor**：32m / 17 项全 PASS（5 项先 FAIL 后修）
- **Assets**：0/0 live slots（资源计划 Flutter slot 与 h5_shell 不符）
- **Git push**：Codeup remote 404（需先建仓）

## 流水线已修复（见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-h5-shell-post-pawioo-fixes-20260707]]）

1. h5_shell 跳过 audit-8/9/10 + form-typography extra
2. H5 Gate 认 inline `<style>`；禁 iconfont 软警告
3. PM/H5 prompt：资源计划、h5 sprite、5 项质量前置
4. 脑库 PASS 无新结论不写 placeholder
5. uupm iconStyle Style Config 抽卡
6. 《H5去风味规范》§8.5 图标资源

## 重跑前操作（本会话）

- A-Crush / global-brain 分批 `git commit`
- 重置 Pawioo：`contentpack-registry` · `deck-combo-ledger` · `h5-shell-combo-ledger` · `batch-runs`
- 删除 `output/Pawioo-Flutter/`（全新断点）

## 重跑命令

```bash
cd cursor-ios-batch
./run.sh --name Pawioo --skip-images --skip-assets
```

## 协作约定（下一阶）

用户 **直接改 Pawioo 产出** → Agent **读 diff 反推** prompt / gate / doc / 单测维护。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-h5-shell-post-pawioo-fixes-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
