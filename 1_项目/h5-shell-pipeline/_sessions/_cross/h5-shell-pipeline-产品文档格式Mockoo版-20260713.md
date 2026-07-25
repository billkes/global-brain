# h5-shell-pipeline — 产品文档格式 Mockoo 版 + 批前叙事 / plan.gate

> 日期：2026-07-13  
> 仓库：`h5-shell-pipeline`  
> 活跃包：Buildioo（TEST-0714，`build.agent` 前）

## 会话结论（一句话）

`{全称}.md` 以 **Mockoo - Steady & Revise** 为唯一正式模板（四节 + 审核演示路线）；撤回 Hathoo 简版与「差异化抽卡落地」；同批完成自拟主题叙事与 plan.gate 软硬分层 + repair 续跑。

---

## 1. 产品文档 `{全称}.md` 格式定稿

### 背景

- 曾误用 Hathoo-OC `Hathoo - Neat & Hold.md` 作样例 → 仅 产品定位 / 核心流程 / 技术形态 / Listing，过简。
- 曾加「差异化抽卡落地」六行 → 用户明确不要（非 PM 抽卡流水线职责）。
- 用户贴出 **Mockoo - Steady & Revise** 全文 → 确认为最新版。

### 正式四节（`####` + 节间 `---`）

| 节 | 内容 |
|----|------|
| 产品概述 (Product Overview) | 两段描述 + **差异化角度（PM Deck：`primaryUserGoal`）** + **受众与场景** + Privacy/User Agreement |
| App Store Listing | Subtitle / Promo / Description / Keywords（英文） |
| 业务流程总结 | Hub + 编号主线 1–8 + 跨模块 ASCII + **差异化价值** |
| 审核 / 演示路线（点击版） | 时长与 Tab 固定、演示数据表、分阶段 Step 表、路线 ASCII、固定数据、覆盖说明、审核 FAQ |

### 与 `功能文档.md` 分工

| 文档 | 受众 | 语言 |
|------|------|------|
| `{全称}.md` | 上架叙事 + **审核点击脚本** | 中文为主，Listing 英文 |
| `功能文档.md` | 实现规格 + plan.gate SPEC | 英文 |

### 已改文件（h5-shell-pipeline）

- `docs/H5壳产品文档格式.md` — 完整模板 + Mockoo 节选
- `prompts/h5_shell/phase_pm_ui_plan.txt` — Deliverable 1b
- `scripts/batch/csv_prompt_blocks.py` — `csv_full_name_block`
- `docs/rules/批次准备规则.md` · `docs/rules/H5壳包开发规则.md`

### 明确不做

- 不在 `{全称}.md` 写 PM 抽卡六行（`pm_differentiation` 牌组已撤回）
- 不以 Hathoo 简版作 Agent 必读样例

---

## 2. 自拟主题 + 批前叙事（同会话前期）

| 模块 | 文件 | 职责 |
|------|------|------|
| 一句话 → CSV | `task_compose_theme.py` | 填充主题叙事列 |
| 叙事硬拒 | `theme_audit.py` | `task-ready` 挂 `batch_firewall` |
| topology 推荐 | `interaction_topology.py` | `recommend_topology_ids` |
| CLI | `task_cli.py` | `task-compose-theme` |

环境：`task-compose-theme --check` 仅校验不写 CSV。

---

## 3. plan.gate 软硬分层 + repair 续跑

### 分层

| 级别 | 典型项 |
|------|--------|
| **HARD** | `功能文档.md` / `{全称}.md` / 登记表 / 视觉蓝图 / 视觉锁 / MASTER / 产包计划·资源计划 **文件缺失**；JSON 非法；H5 登记必填空 |
| **SOFT** | SPEC / FLOW / SEL 深度、蓝图深度、Data Contract、§ 标记等 → 默认 WARN |

### 续跑

- `plan_gate_repair.py` + `phase_plan_gate_repair.txt` + `pipeline_v3_runner.py`
- 环境变量：`STRICT_PLAN_GATE=1` 全硬拒；`ENABLE_PLAN_GATE_REPAIR`；`PLAN_GATE_REPAIR_MAX_ROUNDS`（默认 2）

### 测试

- `test_theme_audit.py` · `test_plan_gate_repair.py` 等约 23 passed

---

## 4. 撤回项（误解 Hathoo 需求）

已删除：`pm_differentiation.py`、牌组 JSON、ledger、`test_pm_differentiation.py` 及 pipeline 中 `pm_deck_block` 接线。

---

## 5. 待验证（Buildioo）

```
task-compose-theme → task-fill --force → task-ready → ./run.sh --name Buildioo
```

产出应含 `Buildioo - Calm & List.md`，结构对齐 Mockoo 四节。

---

## 导航

- [[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-产品文档Mockoo格式-pitfalls-20260713]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Mockoo]] — 格式样例来源
- `h5-shell-pipeline/docs/H5壳产品文档格式.md`
