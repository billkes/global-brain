# A-Crush · cursor-ios-batch MOC

> 持续活跃的 iOS 马甲包 **A 面** 批量生产项目。  
> 批次台账：`/Users/ios-dev/Desktop/projects/A-Crush/cursor-ios-batch/task.csv`  
> 产出目录：`output/{App}-Flutter/`  
> 包完成判定：以 `task.csv` + `output/` 为唯一真相源；单包完成移入本树 `会话沉淀/`（活库，**不是** `4_归档/`）。

## 核心笔记

- [[A-Crush项目总览]] — 业务定位、主链路、差异化体系
- [[cursor-ios-batch项目地图]] — 目录、Phase 摘要、Git 约定
- [[cursor-ios-batch断点续跑]] — run.sh 续跑机制
- [[cursor-ios-batch已产包修正流程]] — 改名、IAP 前缀、两步法
- [[cursor-ios-batch内购档位维护]] — 12+8 IAP、已产包同步

## 当前批次

- **batchId**：`87-0703-0705`（已全量归档）
- **当前活跃包**：无
- **新建批次**：更新 `task.csv` 注释与数据行；新包首次有会话时先建 `_sessions/索引-<包名>.md`，再回本 MOC 登记。

## 活跃会话（_sessions/）

当前无活跃单包会话；跨包 / 流水线改进会话如下：

- [[_sessions/_cross/cursor-ios-batch-hukess-session-20260704]]
- [[_sessions/_cross/cursor-ios-batch-视觉蓝图-v2-20260705]]
- [[_sessions/_cross/cursor-ios-batch-uupm-abc-integration-20260707]] — uupm ABC 拆借（**已 supersede**，见流水线 MOC）
- [[_sessions/_cross/索引-V3-skill单Agent]] — V3 skill 运行时 + 单次 build.agent（20260709）
- [[_sessions/_cross/cursor-ios-batch-h5-remote-url-plaza-20260709]] — H5 远程 URL + 广场页流水线改造（20260709）
- [[_sessions/_cross/cursor-ios-batch-流水线改进总结文档-20260709]] — Hathoo+Quiloo 通俗改进总结（临时 md）

## 项目活库

| 目录 | 用途 |
|------|------|
| `_sessions/` | 进行中单包 / `_cross` |
| `会话沉淀/` | 已完成包会话（按包索引） |
| `合包索引/` | B 面 / 批次合包索引 |
| `对话沉淀-流水/` | 跨会话对话流水 |

## 已完成包索引（会话沉淀/）

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]] — 流水线 _cross（10 篇 + 3 子索引）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-四包B面批次]] — Nailoo/Ordiio/Paiooi/Swaioo B 面 + 横向回归（3 篇）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]] — Pawioo h5_shell 试点（34 篇）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]] — Naiioo（37 篇）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]] — Stoioo（34 篇）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]] — Hathoo h5_oc_shell（15 篇 · 20260709 完成）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Quiloo]] — Quiloo h5_swift_shell（7 篇 · 20260710 完成）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]] — Prepoo h5_swift_shell（13 篇 · 20260710 完成）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Mockoo]] — Mockoo h5_swift_shell（8 篇 · 20260711 完成）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]] — Temioo h5_oc_shell（21 篇 · 20260714 完成）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]] — Teavoo h5_swift_shell + Flutter（20260714 完成）

> 更早批次见 `会话沉淀/` · `合包索引/` · `对话沉淀-流水/`。

## 领域知识（跨批次复用）

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]] — 流水线规范、Phase 演进、H5 Shell、Deck 抽卡
- [[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]] — Flutter 踩坑、架构、测试
- [[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]] — 过审 checklist、4.3 风控
- [[2_领域/UI-设计系统/MOC-UI-设计系统]] — uupm 拆借、反模式、配色字体库
- [[2_领域/Cursor-Agent-工程化/MOC-Cursor-Agent-工程化]] — Agent 上下文隔离

## 关联

- [[1_项目/MOC-项目]] — 全局项目入口
- [[2_领域/MOC-领域]] — 跨项目标准
- [[4_归档/MOC-归档]] — 真失效项目 / 过期规则（不含本树活库）
