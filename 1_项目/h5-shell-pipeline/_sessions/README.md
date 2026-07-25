# h5-shell-pipeline 会话沉淀（`_sessions/`）

> **2026-07-13 起**：`h5-shell-pipeline-<项目>-<主题>-<日期>.md` 类单次迭代记录落此目录。

## 目录约定

```
h5-shell-pipeline/
├── agent-distilled/   # 产包 Agent 投影源（白名单；见该目录 README）
└── _sessions/
    ├── README.md          # 本说明
    ├── 索引-流水线.md      # 流水线级会话索引
    ├── _cross/            # 跨包/流水线架构会话
    └── <包名>/            # 单包会话（如 Buildioo）
```

**`agent-distilled/`**：提纯后的短文，供流水线拷进 `skill-input/distilled/`。  
**禁止**把 `_sessions`、加工 checklist 原文放进导出区。

## 进行中 vs 已完成包

| 判定 | 来源 | 落点 |
|------|------|------|
| 进行中 | 在 `h5-shell-pipeline/task.csv` 或 `output/` 中 | `1_项目/h5-shell-pipeline/_sessions/<项目>/` |
| 已完成包 | 不在上述两处 | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/<项目>/`（共享活库，不是 `4_归档/`） |

当前活跃：Peopio · Yeario（batch TEST-0717）；Buildioo · Prompio · Dawnii · Seriyy · Letioo · Meowio（batch TEST-0714 / output 仍在）

## 命名规范

```
h5-shell-pipeline-<项目名>-<主题>-<YYYYMMDD>.md
```

## 关联

- [[1_项目/h5-shell-pipeline/agent-distilled/README]] — 产包 Agent 蒸馏导出区
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[h5-shell-动态命名规则v2-pitfalls-20260713]]
- [[h5-design-anti-saas与ambient-canvas-pitfalls-20260713]]
- [[h5-icon-sprite与uupm-brief桥接-pitfalls-20260713]]
- [[h5-shell-产品文档Mockoo格式-pitfalls-20260713]]
- [[h5-skill-pages-canonical页面同质化-pitfalls-20260713]]
- [[h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
- [[h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]] — Launch Native 单份 · AppIcon Agent
- [[_cross/h5-shell-pipeline-vite-bundled-vault配图dev服务-20260713]]
