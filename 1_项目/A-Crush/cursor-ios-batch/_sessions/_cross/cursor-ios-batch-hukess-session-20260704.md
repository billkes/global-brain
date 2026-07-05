# cursor-ios-batch 对话沉淀（hukess-end · 2026-07-04）

## 本轮交付总览（批次换批 + 批量命名优化）

| 主题 | 状态 | 说明 |
|------|------|------|
| 批次换批 | ✅ | `87-0701-0703`（7 包）→ `87-0703-0705`（5 包） |
| 旧行备份 | ✅ | 注释指向 `data/registry/task-backup-87-0701-0703-20260703.csv` |
| output 保留 | ✅ | Swaioo / Nailoo / Ordiio / Skinoo / Wardio 目录未删 |
| 本地验签 | ✅ | `task audit --skip-feishu` + `task ready --skip-feishu` 通过 |
| 批量命名 | ✅ | N>1 主题时 **1 次 Agent** → `batch-names.json`，拆成各主题 `_prep` |
| _prep 缓存 | ✅ | 合法 `{code}-names.json` 存在时跳过 Agent |
| 协议风格修复 | ✅ | `task_add` 隐私协议风格仅轮换 **风格1–3**（去掉无效风格4） |
| deck 台账清理 | ✅ | 移除 `add-test` 测试污染条目后提交 |
| 测试 | ✅ | `test_name_generator_batch.py` + 相关用例 10 passed |

**触发链**：换批 5 新包 → Agent 命名 5 次太慢 → 分析耗时 → 实现 `generate_candidates_batch` → 单条试跑 A00006 → `/hukess-end`。

## 耗时（实测 / 预估）

| 场景 | 耗时 |
|------|------|
| 单主题 Agent（A00006，删缓存强跑） | **165.2s ≈ 2.75 min** |
| 2 主题批量 Agent（预估） | **~3–4 min**（非 2× 单条） |
| 5 主题批量 Agent（改后） | **~3 min**（一次会话） |
| 5 主题串行 Agent（改前） | **~11 min** |
| `_prep` 缓存命中 | **<1 s** |
| pytest 10 用例（含 `test_task_add` fill） | **~213 s**（命名 mock 用例 <0.1 s） |

**瓶颈**：Cursor Agent 子进程 + 云端推理；产A 查重在 Python 毫秒级，不是主因。

## 单条试跑（未写 task.csv · A00006）

- 主题：多宠家庭搬家应激记录与安抚方案
- 首选：**Movioo** · `Movioo - Steady & Settle` · `Move00`
- 产出：`output/_prep/A00006-names.json`（10 候选 + product_flow）

## 换批过程踩坑

- 首次 `task add` 因 Agent 校验失败（`Temioy` 音韵 / `Chapter00` 产A 冲突）多次重跑，累计 ~45–50 min 墙钟。
- 5 行批次四维须互不重复（`diversity_cap(5,k)=1`）；`fill --force` 随机抽卡易失败，需 `_assign_diverse_combos` 或手调后 `task fill`。
- 旧实现 `apply_legacy_defaults` 第 4 行填 **风格4** 导致 audit 挂（合法仅 1–3）— 已修。
- attempt 2 在 CSV 已有 5 行时仍 `task add --count 5` 会再加 5 行，须避免整包重跑，失败用 `rename-row` 或修单行。

## Git 提交（hukess-commit · 已完成）

| SHA | 说明 |
|-----|------|
| `963e62f` | `feat(batch): 多主题批量命名一次 Agent 调用` |
| `9ca7808` | `fix(batch): task_add 协议风格限定为风格1-3` |
| `e7f395d` | `chore(batch): 切换批次 87-0703-0705 并登记 5 新包台账` |

提交前已清理 `deck-combo-ledger.json` 中 3 条 `add-test` 测试污染。本地领先 origin **4 commits**。

## 旧批次 output 归档（`_reports` · batchId 87-0701-0703）

换批后 **task.csv 不含** 下列包，但 `output/` 保留；报告目录 `output/_reports/`（38+ 份时间戳日志）。

**最新汇总**（`2026-07-03_10-59-87-0701-0703_batch-report.md`）：

| App | Tester | 备注 |
|-----|--------|------|
| Ordiio | ✅ | 全流程完成 |
| Skinoo | ✅ | 全流程完成 |
| Wardio | ✅ | 全流程完成 |
| Nailoo | ❌ | `flutter test` 失败后程序员修复 Agent **3×900s 挂起**（Cursor 云端连接） |
| Swaioo | ❌ | 同上 Agent 连接失败 |
| Bakioo | ✅ | 同批报告全绿（**不在** task.csv 归档注释 5 包内） |

**Nailoo 断点续跑要点**（`2026-07-02_23-53` / `2026-07-03_10-59` 详细日志）：
- Phase 6 曾挂：`iap_loading`（query 无 finally）、`shell_background`（透明壳缺 GlobalBackground）
- Phase 7：Tester Agent 第 1 轮有改 test 但未跑 test；后续修复 Agent 900s×3 超时

**待办（旧包，与新批独立）**：Nailoo / Swaioo 断点续跑 Phase 7；协议链接见各包 `docs/commands/协议链接命令.md`（Ordiio 等仍待补）。

## 新 5 包（batchId: 87-0703-0705）

| 应用 | 主题 | 全称 |
|------|------|------|
| Paiooi | A00001 | Paiooi - Calm & Gauge |
| Prepoo | A00002 | Prepoo - Calm & List |
| Mockoo | A00003 | Mockoo - Steady & Revise |
| Temioo | A00004 | Temioo - Quiet & Gauge |
| Teavoo | A00005 | Teavoo - Serene & Steep |

## 批量命名改动要点

| | 之前 | 现在 |
|--|------|------|
| `task add --count 5` Agent 次数 | ~5 次 ≈ 11 min | **1 次 ≈ 3 min** |
| 产A 总库拉取 | 每主题 1 次 | **批次 1 次** |
| 重跑且 `_prep` 有效 | 仍调 Agent | **0 Agent** |

**关键文件**：
- `scripts/batch/name_generator.py` — `generate_candidates_batch()`、`_try_load_prep()`、`build_batch_agent_prompt()`
- `scripts/batch/task_pick_theme.py` — 多主题走批量路径
- `prompts/prep/name_candidates_batch.txt` — 批量 Agent prompt 模板
- `scripts/batch/tests/test_name_generator_batch.py`

## 跑批前还需（飞书）

`sync-feishu --dry-run` 显示 5 个新名尚未在飞书主题库/产A 绑定。产包前：

1. 主题库 A00001–A00005 填写应用名（Paiooi 等）
2. 产A 总库登记 5 个新包

然后：

```bash
cd cursor-ios-batch
python3 -m batch task sync-feishu
python3 -m batch task audit
python3 -m batch task ready
./run.sh
```

## 踩坑

- `task add` 四维组合（状态管理/架构/命名规则/编程风格）须批次内互不重复；自动分配可能撞车，需手动调 `task.csv` 后 `task fill-deck`。
- `test_task_add` 会向真实 `deck-combo-ledger.json` 写入 `batchId=add-test` 条目；提交前须清理或改测试隔离 ledger。
- Agent 命名校验偶发失败（副标题/商品Code 规则），可重试或 `--deterministic`。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
