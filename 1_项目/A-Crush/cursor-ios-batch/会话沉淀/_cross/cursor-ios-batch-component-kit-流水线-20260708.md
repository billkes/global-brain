# cursor-ios-batch component_kit 流水线改造会话（20260708）

> 跨包流水线改造：S0–S5.1 全量落地；S6 待新包启用。

## 背景

视觉蓝图仅 Shared Component Whitelist，组件知识无沉淀、实现顺序混乱、H5 去风味分层不清。改造目标：嵌入全局 `component_kit/` 为唯一组件知识源。

## 关键决策

| 决策 | 内容 |
|------|------|
| 双层蓝图 | §Component Selection（选用）+ §Package Token Overrides（尺寸）；**不替换** V2 深度章节 |
| baseline | `baseline.md` 分 §H5 / §Flutter |
| 产包计划 | 强制 §2.x baseline → 组件 → 屏幕 |
| H5 Kit 分工 | component_kit = 语义；kit 11 维 = 风格抽卡 |
| 组件规模 | 56 入库 + 27 不入库；合并 6 类重复语义 |
| 命名 | `upload` → `media_picker`（避机审敏感词） |
| tag vs chip | tag = 静态展示；chip = 可选过滤器；由 agent 抉择 |
| select | agent 决定 dropdown 或 bottom_sheet |

## 阶段产出

| 阶段 | 状态 | 产出 |
|------|------|------|
| S0 | ✅ | 计划 V2 + brain 规范 |
| S1 | ✅ | P0 六文件（README/baseline/tokens + button/input/chip） |
| S2 | ✅ | Prepoo 试点片段 `docs/examples/Prepoo-component-kit-pilot.md` |
| S3 | ✅ | Prompt 全套（Designer/PM+UI/Programmer/H5） |
| S4 | ✅ | `component_kit_index.py` + `pipeline_gates.py` + 夹具 |
| S5.1 | ✅ | 56 组件 md + 6 合并 + README 不入库清单 |
| 包级规则 | ✅ | 6/7 条 .mdc + iron-5/6/7（见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-包级规则升级-20260708]]） |
| S6 | 待办 | 现批次 8 包下一轮流水线启用 |

## 仓库路径

| 区域 | 路径 |
|------|------|
| 组件集合 | `data/static/component_kit/`（56 组件） |
| 规范摘要 | 第二大脑 [[2_领域/cursor-ios-batch-流水线/component-kit-流水线规范]] |
| Gate | `scripts/batch/component_kit_index.py`、`pipeline_gates.py` |
| 试点 | `docs/examples/Prepoo-component-kit-pilot.md` |

## Git 提交（11 commits，本对话 6+5）

本对话后半段 S5.1 五次提交：`bb43d6e` P4 · `607fa5a` P5 · `68f3f9e` 保留新增 · `d7dc350` 合并 · `cff0194` 索引。

## 合并规则（6 类）

toast→snackbar · modal/alert→dialog · action_sheet→bottom_sheet · steps→timeline · linear/circle_progress→loading_spinner · image_preview→image_view

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- [[2_领域/cursor-ios-batch-流水线/component-kit-流水线规范]]
- [[2_领域/cursor-ios-batch-流水线/component-kit-组件选型审计-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
