# 单项目会话沉淀（`_sessions/`）

> **2026-07-05 起**：`cursor-ios-batch-<项目>-<主题>-<日期>.md` 类单次迭代记录统一落此目录。  
> **2026-07-05 PARA 改造**：路径迁至 `1_项目/A-Crush/cursor-ios-batch/_sessions/`。

## 目录约定

```
_sessions/
├── README.md          # 本说明
├── _cross/            # 跨项目/批次会话（hukess-session、视觉蓝图 等）
├── Paiooi/            # 当前活跃包（87-0703-0705）
└── （归档包见 4_归档/会话沉淀-已完成/）
```

## 活跃 vs 归档

| 判定 | 来源 | 落点 |
|------|------|------|
| 活跃 | 在 `task.csv` 或 `output/` 中 | `1_项目/A-Crush/cursor-ios-batch/_sessions/<项目>/` |
| 归档 | 不在上述两处 | `4_归档/会话沉淀-已完成/<项目>/` |

当前活跃：Paiooi · Nailoo · Swaioo · Ordiio · Prepoo · Mockoo · Temioo · Teavoo（后四个待产，尚无会话）

## 检索优先级

| 优先级 | 路径 | 用途 |
|--------|------|------|
| 高 | `00_meta/MOC-全局大脑` → `1_项目/.../MOC-<项目>` | 入口导航 |
| 高 | `2_领域/iOS-Flutter-开发/` | 跨项目踩坑 |
| 高 | `2_领域/App-Store-审核风控/` | 审核 checklist |
| 低 | `_sessions/<项目>/` | 单包单次会话；**仅当前任务命中该项目时深读** |
| 最低 | `4_归档/` | 过期归档 |

## 命名规范

```
cursor-ios-batch-<项目名>-<主题>-<YYYYMMDD>.md
```

示例：`cursor-ios-batch-Paiooi-iap-loading-20260704.md` → `_sessions/Paiooi/`

## 关联

- [[MOC-全局大脑]] — 顶层入口
- [[提纯节奏]] — 跨项目共性提纯规则
- [[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]] — 提纯目标

## 图谱导航

- 活跃包索引：[[_sessions/索引-Paiooi]] — Paiooi 会话清单
- 新会话文末须加 `## 导航`，链回对应包索引或 [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]

