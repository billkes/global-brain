# H5 壳 `{全称}.md` · Mockoo 格式 pitfalls（20260713）

> Hathoo 简版 vs Mockoo 完整版混用会导致 Agent 产出过浅、缺审核演示路线。

## 1. 勿用 Hathoo 简版作 h5-shell-pipeline 模板

| 项 | 说明 |
|----|------|
| **现象** | Agent 产出仅 产品定位 / 核心流程 / 技术形态 / Listing，无业务流程编号主线与 28 步审核路线 |
| **根因** | 样例指向 Hathoo-OC 短文档，与 Mockoo 上架+演示脚本范式不一致 |
| **修复** | `docs/H5壳产品文档格式.md` 与 `phase_pm_ui_plan.txt` Deliverable 1b 统一引用 **Mockoo - Steady & Revise** 四节结构 |
| **案例** | [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-产品文档格式Mockoo版-20260713]] |

## 2. 勿在 `{全称}.md` 写「差异化抽卡落地」六行

| 项 | 说明 |
|----|------|
| **现象** | 文档出现 核心目标/主输入/主列表/招牌功能/付费点/空态 六 bullet，与 PM 牌组字段重复 |
| **根因** | 误将 PM Deck 抽卡字段塞进中文产品文档 |
| **修复** | 差异化写在 **产品概述 → 差异化角度（`primaryUserGoal`）** 一段话；实现细节在 `功能文档.md` |
| **禁止** | 恢复 `pm_differentiation` 牌组写入 `{全称}.md` |

## 3. 审核演示路线不可省略

| 项 | 说明 |
|----|------|
| **现象** | 缺 Step 表 / 固定数据 / FAQ，真机验收与 App Review 演示无脚本 |
| **根因** | 把 `{全称}.md` 当纯营销文案 |
| **修复** | 第四节 **审核 / 演示路线（点击版）** 必填：导入/清空表、分阶段 Step、ASCII 总览、覆盖说明、被问到时怎么答 |
| **先例** | Mockoo QA 按 `Mockoo - Steady & Revise.md` Step 10–14 走匹配闭环（[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-匹配结果与导航栈-20260710]]） |

---

## 导航

- [[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- `h5-shell-pipeline/docs/H5壳产品文档格式.md`
