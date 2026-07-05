# cursor-ios-batch 2026-07 task.csv 平铺重构

> 项目路径：`A-Crush/cursor-ios-batch`  
> 分支：`billkes/release/2.0.0`（2026-07-02 提交后领先 origin 17 commit）  
> 已提炼至 `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` §1–3、§5、§15；本文件作 inbox 快照与待办索引。

---

## 1. 架构变更摘要

| 项 | 旧 | 新 |
|----|----|-----|
| **台账** | `tasks/{批次}/data.csv` + 辅助 txt | 根目录 **`task.csv`**（唯一真相源） |
| **列数** | 10 列 + 运行时 queue | **34 列**（10 基础 + 主题库 7 列 + mainFeature/tabs + PM 六维 + Designer 七维） |
| **主题字段** | 单列 `themeAngle`（英文 desc） | 平铺：**主题编号 / 中文主题 / 赛道分类 / 目标人群 / 核心场景 / 本地功能 / productFlow** |
| **output** | `output/{日期}-{序号}-{批次}/{App}-Flutter/` | **平铺** `output/{App}-Flutter/{App}/` |
| **报告** | 批次子目录内 | `output/_reports/` |
| **历史快照** | `data/archive/legacy-tasks/`、`approved-*.txt` | **已删除**；以 `registry/contentpack-registry.json` + 在线表格为准 |
| **主题库 CSV** | `data/imports/*主题库*.csv` 人工导出 | **已停维护本地导出**；下一轮改 **在线表格直读**（见 §6） |
| **Git** | 脚本不做 git，全人工 | Phase 3 后 `git init`；Phase 3–10 固定 message commit；有「仓库地址」则单包结束 push |
| **废弃 CLI** | `migrate-layout`（tasks→平铺 output） | 已删；一次性 `migrate-theme-columns` 替代 themeAngle 迁移 |

---

## 2. task.csv 准备阶段（跑批前）

```bash
cd cursor-ios-batch
python3 -m batch task fill      # 四维 + PM 六维 + Designer 七维 → task.csv
python3 -m batch task audit     # 批内唯一 + 跨批 60 天冷却（严格）
python3 -m batch task ready     # 产包前验签
./run.sh                        # 只读 task.csv，Phase 1 不再运行时 assign_deck()
```

- **`# batchId:`** 注释标识当前批次（例：`87-0701-0703` 合并 12 行）。
- **0630 根因**：PM/Designer 维批内唯一 + 跨批冷却；`task audit` 严格、`batch_firewall` 冷却仅警告。
- **Designer deck（2026-07-02）**：七维全落 `task.csv`；Phase 2 只读 CSV，不再 hash；`primaryUserGoal` → `mainFeature`。
- **colorTemperature 扩池（2026-07-02）**：16 → 30 张；见 `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-designer-deck-colorTemperature扩充-20260702.md`。
- **`CsvTaskRow.theme_angle`**：运行时 property，从平铺列拼英文 desc（兼容旧 pipeline）。

---

## 3. 关键模块

| 模块 | 路径 | 作用 |
|------|------|------|
| schema | `scripts/batch/task_schema.py` | 27 列定义、`THEME_LIBRARY_COLUMNS` |
| theme 字段 | `scripts/batch/theme_fields.py` | 平铺列 ↔ themeAngle 互转 |
| theme 索引 | `scripts/batch/theme_library.py` | 扫 `*主题库*.csv` 按应用名 join（临时，待在线化） |
| 迁移 | `scripts/batch/migrate_theme_columns.py` | CLI `migrate-theme-columns` |
| Git | `scripts/batch/git_ops.py` | Phase commit + optional push |
| 运行记录 | `data/registry/batch-runs.json` | 每次 `./run.sh` 写入 |
| registry | `contentpack-registry.json` | append 时带 `batchId` |

---

## 4. Git commits（2026-07-02 本轮）

| SHA | 说明 |
|-----|------|
| `784b0dd` | feat(batch): migrate to task.csv ledger, flat output, and phase Git sync |
| `39bf80a` | chore(data): drop legacy archive and local theme import CSV |
| `ba30adb` | refactor(batch): remove migrate-layout CLI |
| `9a102dd` | feat(batch): flatten theme library columns in task.csv |

---

## 5. 数据目录现状

```
data/
├── static/       # IAP 模板、Privacy、AppIcon、Dart 模板
├── registry/     # contentpack / tool / 四维 / batch-runs
├── decks/        # pm-deck、designer-deck
├── evolution/    # 进化知识库
└── imports/      # 仅保留产 A 总库 CSV（名称 + 首个商品Code）
```

- **产 A 总库**：飞书 Bitable 在线只读（`feishu prod-a check`）；**不再**保留 `imports/*.csv`。
- **主题库（三）本地 CSV**：用户确认**有意删除**，非误删；维护成本高于预期。

---

## 6. 待办（下一轮对话）

- [ ] **主题库在线表格直读**：替代 `data/imports/*主题库*.csv` 与 `43-analysis/*/data/*主题库*.csv` 手工路径。
- [ ] 设计：飞书/多维表格 API vs 定时 export webhook；与 `task fill` / ios-01 的衔接点。
- [ ] 文档：`docs/01-使用方式.md` 等仍可能引用 `tasks/`、`themeAngle`，需扫一遍对齐。

---

## 7. 关联

| 文档 | 路径 |
|------|------|
| 项目地图（已更新） | `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` |
| A-Crush 总览（结构段已更新） | `1_项目/A-Crush/cursor-ios-batch/A-Crush项目总览.md` |
| 0630 4.3 复盘 | `2_领域/App-Store-审核风控/0630-4.3复盘结论.md` |
| Git 手册 | 项目 `docs/commands/Git仓库操作命令.md` |

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
