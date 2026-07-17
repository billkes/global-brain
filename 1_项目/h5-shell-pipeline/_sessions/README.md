# h5-shell-pipeline 会话沉淀（`_sessions/`）

> **2026-07-13 起**：`h5-shell-pipeline-<项目>-<主题>-<日期>.md` 类单次迭代记录落此目录。

## 目录约定

```
_sessions/
├── README.md          # 本说明
├── 索引-流水线.md      # 流水线级会话索引
├── _cross/            # 跨包/流水线架构会话
└── <包名>/            # 单包会话（如 Buildioo）
```

## 活跃 vs 归档

| 判定 | 来源 | 落点 |
|------|------|------|
| 活跃 | 在 `h5-shell-pipeline/task.csv` 或 `output/` 中 | `1_项目/h5-shell-pipeline/_sessions/<项目>/` |
| 归档 | 不在上述两处 | `4_归档/会话沉淀-已完成/<项目>/` |

当前活跃：Peopio · Yeario（batch TEST-0717）；Buildioo · Prompio · Dawnii · Seriyy · Letioo · Meowio（batch TEST-0714 / output 仍在）

## 命名规范

```
h5-shell-pipeline-<项目名>-<主题>-<YYYYMMDD>.md
```

## 关联

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[h5-shell-动态命名规则v2-pitfalls-20260713]]
- [[h5-design-anti-saas与ambient-canvas-pitfalls-20260713]]
- [[h5-icon-sprite与uupm-brief桥接-pitfalls-20260713]]
- [[h5-shell-产品文档Mockoo格式-pitfalls-20260713]]
- [[h5-skill-pages-canonical页面同质化-pitfalls-20260713]]
- [[h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
- [[h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]] — Launch Native 单份 · AppIcon Agent
- [[_cross/h5-shell-pipeline-vite-bundled-vault配图dev服务-20260713]]
