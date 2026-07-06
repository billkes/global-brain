# Cursor Pro 用量基线 · 账期 1（模板）

> 完整 Pro 额度用尽后复制本模板，改名为 `baseline-pro-账期N-YYYYMMDD.md` 并回填。

## 账期元数据

| 字段 | 值 |
|------|-----|
| 账期起止 | YYYY-MM-DD ~ YYYY-MM-DD |
| 计划 | Pro |
| 额度是否用尽 | 是 / 否 |
| 原始 CSV | `usage-events-账期N-YYYYMMDD.csv`（路径） |
| 主要工作 | cursor-ios-batch · 包名列表 · 其他项目 |
| Dashboard 触顶 | 是 / 否 / 未记录 |

## 汇总（Agent 从 CSV 回填）

| 指标 | 值 |
|------|-----|
| Included 事件数 | |
| Errored 事件数 | |
| Total Tokens 合计 | |
| Input (w/o Cache) 合计 | |
| Cache Read 合计 | |
| Output 合计 | |
| **有效 Token**（in_wo + output） | |
| Cache / Total 占比 | |
| Output / Total 占比 | |
| 冷启动率（cache < 20 万） | |

## 模型分布

| 模型 | 事件数 | Total Tokens | 占比 |
|------|--------|--------------|------|
| composer-2.5-fast | | | |
| gpt-5.3-codex | | | |
| 其他 | | | |

## 单次事件分布（Total Tokens）

| 统计量 | 值 |
|--------|-----|
| 中位数 (p50) | |
| p90 | |
| p95 | |
| 最大值 | |
| 均值 | |

## 第二大脑工作量对照

| 指标 | 值 |
|------|-----|
| `_sessions` 会话笔记数 | |
| 涉及包数 | |
| 平均每会话事件数 | |
| 平均每会话有效 Token | |
| 平均每会话 Total Tokens | |

### 分包会话数

| 包 | 会话数 |
|----|--------|
| | |

## 高峰时段（UTC+8）

| 时段 | 事件数 | Total Tokens | 备注 |
|------|--------|--------------|------|
| | | | |

## 异常模式记录

- [ ] 大 input_wo 集群（并行 Agent / 连续开新会话）
- [ ] 冷启动偏多（cache 复用差）
- [ ] 非 batch 项目混入高消耗
- [ ] Max Mode 开启
- [ ] 其他：

## 结论标签

| 维度 | 判定 |
|------|------|
| 额度用尽是否合理 | 合理 / 偏高 / 偏低 |
| Cache 效率 | 高 / 中 / 低 |
| 结构健康度 | 健康 / 需优化 |
| 日后预算参考 | 四包并行日约 ___ M 有效 token；单包维护日约 ___ M |

## 备注

（自由记录：触顶前最后几天工作类型、是否混用 Cloud Agent 等）

## 导航

- 上级：[[3_资源/cursor-usage/README]]
- 对照样本：[[sample-高强度单日-20260706]]
