# cursor-ios-batch · 副标题 A 面词批内去重（2026-07-08）

> **批次**：87-0703-0705（8 包）  
> **现象**：全称副标题 A 面词（`Calm` / `Warm` / `Glow` 等）在同一批次反复扎堆，需手工改名。  
> **结论**：流水线已根治——`pick-theme` / `rename-row` 走 `select_diverse`，`task audit` 拦截扎堆。

## 问题演进

| 轮次 | 扎堆词 | 涉及包 | 处置 |
|------|--------|--------|------|
| 1 | Calm | Quoioo / Yogioo / Penioo（后改 Stoioo / Zenioo / Quiloo） | 手工换名 + commit `418fdba` |
| 2 | Warm | Stoioo + Zenioo | 根治代码 + Zenioo→Hathoo（Neat） |

## 根因

1. LLM 候选池每组 **#1 首选** 多为 `Calm` 或 `Warm`
2. `pick-theme` 固定取 `candidates[0]`，批内无 A 面词上限
3. 仅校验产A 总库去重，未校验批内副标题 A 面词分布

## 修复（已落地）

### 规则层 `name_rules.py`

- `SUBTITLE_A_FACE_WORDS`（10 词池）
- `a_face_batch_limit(n)` = `diversity_cap(n, 10)`（8 包时上限 **1 次/词**）
- `audit_subtitle_a_face_diversity()` — audit 用
- `pick_diverse_candidate_index()` — 从池内挑首个合法且未超限候选

### 流水线接入

| 模块 | 改动 |
|------|------|
| `name_pool.py` | `ThemeNamePool.select_diverse()` |
| `task_pick_theme.py` | pick / rename 走 diverse；修 `_row_from_candidate` 语法断裂 |
| `task_audit.py` | `audit_task_csv` 增 A 面词批内校验 |
| `task_add.py` | audit 含「A 面词」失败时触发 rename/refill |
| `name_generator.py` | batch 生成 + prompt 约束多样化 |
| `prompts/prep/name_candidates*.txt` | 增 A 面词批内多样化说明 |

### 单测

- `test_subtitle_a_face_diversity.py`
- `test_pick_theme_a_face.py`

## 本批最终 A 面词分布

| 包 | 全称 A 面 |
|----|-----------|
| Prepoo | Calm |
| Mockoo | Steady |
| Temioo | Quiet |
| Teavoo | Serene |
| Naiioo | Glow |
| Stoioo | Warm |
| Hathoo（原 Zenioo） | Neat |
| Quiloo | Pure |

`task audit --skip-feishu` 已通过。

## Git 提交

| commit | 说明 |
|--------|------|
| `b7907af` | A 面词去重规则 + name_pool |
| `93f5023` | pick/rename/audit/generator 接入 |
| `6820948` | 命名 prompt 约束 |
| `88bb90f` | Hathoo 换名 + ledger/备份同步 |

## 运维备忘

- 审核拒绝：`python3 -m batch task rename-row --name <App>`（自动 diverse 前进）
- 手改 task.csv 后需重建侧车 `task.csv.name-pools.json`（gitignore）
- rename 后同步 `deck-combo-ledger.json` 的 `app` 字段

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- 共性 pitfall：[[2_领域/cursor-ios-batch-流水线/副标题A面词批内去重-pitfalls-20260708]]
- 关联规范：[[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-批次准备pick-theme-20260702]]
- 前序手改：commit `418fdba`（Calm 扎堆）
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
