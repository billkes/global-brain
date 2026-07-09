# cursor-ios-batch · 流水线改进总结文档（Hathoo + Quiloo）

> 2026-07-09 · 跨包 · 临时对外说明文档

## 背景

Hathoo（`h5_oc_shell`）与 Quiloo（`h5_swift_shell`）自动产包均已跑通。本对话整理**通俗版**改进说明，供批次内传阅；详细 pitfall 仍以 global-brain 会话与 `2_领域/` 为准。

## 产出

| 位置 | 文件 |
|------|------|
| A-Crush（与 task.csv 同级） | `cursor-ios-batch/流水线改进总结-Hathoo-Quiloo-20260709.md` |

## 对话要点

### 1. task 是否支持 OC / Swift 维度抽卡

**支持。** `task add` / `task fill` 对 `h5_oc_shell` / `h5_swift_shell` 会抽：四维 → PM+Designer 13 维 → Bridge 七维（native deck，`webviewEngine` 按 pack_type 锁定）→ Kit 十一维。

### 2. 总结文档迭代

| 轮次 | 调整 |
|------|------|
| 初稿 | 专业版：V3 步骤、gate、deck 列名等 |
| 精简 | 去内部术语，1～2 屏，概念一点即通 |
| 侧重优势 | 突出产包时间：单次 Agent、~10 步、撞题前置、Hathoo 后半段 8s |
| 模型 | grok-4.5-fast-high；时间以 `batch-runs.json` 本地 UTC+8 为准（非 Cursor 账单 UTC） |
| 范围 | **不写 10+20 的「20」**——部署/联调等人工尚未开始 |

### 3. 实测数据（日志）

| App | startedAt | 模型 | tokens |
|-----|-----------|------|--------|
| Hathoo | 2026-07-09 14:37:10 | grok-4.5-fast-high | 449.4 万 |
| Quiloo | 2026-07-09 14:39:58 | grok-4.5-fast-high | 447.8 万 |

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Quiloo]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-h5-remote-url-plaza-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/索引-V3-skill单Agent]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
