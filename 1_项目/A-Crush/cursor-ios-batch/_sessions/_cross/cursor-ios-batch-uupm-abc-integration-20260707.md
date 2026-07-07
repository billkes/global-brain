# cursor-ios-batch · uupm ABC 三路拆借集成

> 日期：2026-07-07  
> 范围：跨项目流水线（`_cross`）  
> 上游：`ui-ux-pro-max-skill`（MIT）

## 背景

分析 `ui-ux-pro-max-skill` 对 `cursor-ios-batch/run.sh` 的价值：run.sh 本身只是 venv + `python3 -m batch` 入口，**直接用处为零**；但对 Phase PM+UI 的「视觉总纲层」有可插拔增值。决策：**不整包接入 CLI**，拆借 CSV 数据融入现有 deck + prompt + 规范。

## 路径 A — 反模式注入

| 项 | 落点 |
|----|------|
| 速查表 | `2_领域/UI-设计系统/UI反模式速查表.md` |
| 运行时 | `scripts/batch/uupm_anti_patterns.py` |
| Prompt | `phase_pm_ui_plan.txt` → `${UI_ANTI_PATTERNS_BLOCK}` |
| Pipeline | `pipeline.py` → `_ui_anti_patterns_block()` |

按 `赛道分类 / 中文主题 / 目标人群` 匹配 `ui-reasoning.csv`，注入 3–8 条 Anti-Patterns；视觉蓝图强制 **Anti-Patterns (AVOID)** 小节；审计计划要求 ≥1 audit-extra 源自该列表。

## 路径 B — Designer 卡池扩容

| 项 | 落点 |
|----|------|
| 源快照 | `cursor-ios-batch/data/uupm-source/*.csv` |
| 归档 | `3_资源/uupm-源数据/` |
| 产物 | `data/decks/uupm-designer-ext.json` |
| 同步 | `python3 -m batch.uupm_deck_sync` |
| Merge | `decks.merge_uupm_designer_pools` ← `deck_combo_picker` / `csv_tasks` |

扩展规模（在原有 30 张/维基础上追加）：

- colorTemperature +192
- typographyPersonality +74
- shapeLanguage +84
- heroVisualMotif +84
- interactionFlavor +16
- iconStyle +19

**注意**：已写入 task.csv 的 13 维 deck 值不变；uupm 主要影响新 `batch task fill` 候选池与 PM+UI 反模式。

## 路径 C — Flutter Stack 对齐

- `docs/Flutter UI规范.md` 新增 **§11 Flutter Stack Guidelines (uupm 对齐)**
- 覆盖：LayoutBuilder/375pt、ListView.builder、PopScope、RepaintBoundary、dispose、a11y、prefers-reduced-motion
- `phase_pm_ui_plan.txt` / `phase_programmer.txt` 已引用 §11

## 运维

```bash
cd cursor-ios-batch && source .venv/bin/activate
python3 -m batch.uupm_deck_sync   # 更新 uupm 快照后
```

`run.sh` 首次初始化：若缺少 `uupm-designer-ext.json` 自动 sync。  
`config.env` §11 有说明。

## 测试

`scripts/batch/tests/test_uupm_integration.py` — 8 项，与 deck 测试一并通过。

## 不可替代（仍走批次 V2 深度模板）

Per-screen Layout、Overlay & Feedback、Export Card Layer Stack、IAP Store Layout Canon、Form hintStyle=style 同 token 等 — uupm 不覆盖。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[2_领域/UI-设计系统/MOC-UI-设计系统]]
- [[2_领域/UI-设计系统/uupm-拆借索引]]
- [[2_领域/UI-设计系统/UI反模式速查表]]
