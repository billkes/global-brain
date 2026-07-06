# Cursor Usage 用量基线

> 归档 Cursor Pro 账期 CSV，与第二大脑 `_sessions` 工作量对照，建立额度消耗基线。

## 目录

| 文件 | 用途 |
|------|------|
| [[baseline-pro-账期1-模板]] | 完整 Pro 账期用尽后的回填模板（复制后改名） |
| [[sample-高强度单日-20260706]] | 2026-07-06 单日高强度样本（四包并行） |

## CSV 导出步骤

1. Cursor → Settings → Usage → Export（或 Dashboard 导出 `usage-events-*.csv`）
2. 覆盖**完整账期**（Pro 重置日到用尽日），不要只截单日
3. 原始 CSV 可放本目录：`usage-events-账期1-YYYYMMDD.csv`（可选归档）
4. 触发分析时提供：**CSV 路径 + 账期起止 + 是否已用尽**

## CSV 字段说明

| 列 | 含义 | 分析用途 |
|----|------|----------|
| `Date` | 事件时间（UTC） | 按日/小时分布、并行集群检测 |
| `Kind` | `Included` / `Errored, No Charge` 等 | 计费 vs 免费错误 |
| `Model` | `composer-2.5-fast` / `gpt-5.3-codex` 等 | 模型占比 |
| `Max Mode` | Yes / No | 是否高成本模式 |
| `Input (w/ Cache Write)` | 写入 cache 的 input | 通常较少 |
| `Input (w/o Cache Write)` | **新灌入上下文** | 有效消耗核心指标 |
| `Cache Read` | 从 cache 读取 | 账单统计口径会抬高 total；计费通常低于新 input |
| `Output Tokens` | 模型输出 | 生成量 |
| `Total Tokens` | 合计 | 账单展示口径 |
| `Cost` | `Included` / 金额 | 是否触顶或超额 |

## 核心分析指标

分析时优先看 **有效 Token** = `Input (w/o Cache Write)` + `Output Tokens`，而非裸 `Total Tokens`。

| 指标 | 计算 | 健康参考 |
|------|------|----------|
| Cache 占比 | cache / total | 长会话 Agent 工作通常 > 80% |
| 冷启动率 | cache < 20 万的事件占比 | < 15% 为佳 |
| Output 占比 | output / total | UI/改码任务通常 < 5% |
| 每会话成本 | 总有效 token ÷ `_sessions` 笔记数 | 账期基线建立后对比 |
| 大上下文注入 | input_wo > 10 万次数 | cursor-ios-batch 常见，关注是否可合并会话 |

## 与第二大脑对照

分析时自动交叉：

- `1_项目/A-Crush/cursor-ios-batch/_sessions/` — 会话笔记数、包分布
- `MOC-cursor-ios-batch` — 活跃包列表
- 同期 `_cross` 会话 — 跨包回归等额外消耗

## 新账期落盘流程

1. 复制 [[baseline-pro-账期1-模板]] → `baseline-pro-账期N-YYYYMMDD.md`
2. 填入账期元数据 + 汇总表（可由 Agent 从 CSV 计算回填）
3. 更新本 README 目录表
4. 在 [[3_资源/MOC-资源]] 链入新 baseline

## 导航

- 上级：[[3_资源/MOC-资源]]
