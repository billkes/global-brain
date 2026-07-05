# 单项目会话沉淀（`_sessions/`）

> **2026-07-05 起**：`cursor-ios-batch-<项目>-<主题>-<日期>.md` 类单次迭代记录统一落此目录；`01_tech_common/` 顶层仅保留跨项目通用文档。

## 目录约定

```
_sessions/
├── README.md          # 本说明
├── _cross/            # 跨项目/批次会话（hukess-session、B面checklist 等）
├── Bakioo/            # 单包会话（designer / pm / programmer / tester …）
├── Fanioo/
├── Nailoo/
├── Ordiio/
├── Paiooi/
├── Skinoo/
├── Swaioo/
└── Wardio/
```

## 检索优先级

| 优先级 | 路径 | 用途 |
|--------|------|------|
| 高 | `01_tech_common/*.md`（顶层） | 跨项目踩坑、流水线、模板 |
| 高 | `02_audit_risk/` | 审核风控、checklist |
| 中 | `03_inbox/` | 临时收件、项目索引 |
| 低 | `01_tech_common/_sessions/<项目>/` | 单包单次会话；**仅当前任务命中该项目时深读** |
| 最低 | `04_archive/` | 过期归档 |

## 新老兼容（2026-07-05）

- **canonical 路径**：`_sessions/<项目>/<文件名>.md` 或 `01_tech_common/cursor-ios-batch-*.md`（流水线）
- **已移除**：`03_inbox/` 与 `01_tech_common/` 顶层的迁移 stub 跳转文件（2026-07-05）
- Agent **写入**只落 `_sessions/` 或顶层 pitfalls；**读取**直接用 canonical 路径

## 命名规范（新产出）

```
cursor-ios-batch-<项目名>-<主题>-<YYYYMMDD>.md
```

示例：`cursor-ios-batch-Paiooi-iap-loading-20260704.md` → `_sessions/Paiooi/`
