# 4_归档 MOC

> **真归档**：已失效项目、过期规则。只读参考，不主动写入。  
> 单包完成的会话 / 合包索引 / 对话流水 **不属于本层**，见项目活库。

## 子目录

- [[4_归档/online-doc/MOC-online-doc]] — 在线协议发布（20260711 归档）
- [[4_归档/旧规则与脚本/]] — 过期 SKILL

## 勿与下列活库混淆

以下挂在 `1_项目/A-Crush/cursor-ios-batch/`，持续维护、可继续写入：

| 活库 | 用途 |
|------|------|
| [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/]] | 已完成包的会话沉淀（按包） |
| [[1_项目/A-Crush/cursor-ios-batch/合包索引/]] | B 面 / 批次合包索引 |
| [[1_项目/A-Crush/cursor-ios-batch/对话沉淀-流水/]] | 跨会话对话流水 |

入口：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]

## 真归档判定

- 整个项目停用、规则作废 → 迁入本层（需用户确认）
- **不是**：单包从 `task.csv` / `output/` 退出（那只是移入项目内 `会话沉淀/`）

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]] — 持续活跃项目
- [[00_meta/MOC-全局大脑]] — 顶层入口
