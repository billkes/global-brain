# agent-distilled — 产包 Agent 可读投影源

> **唯一白名单导出区**。流水线只应拷贝本目录到  
> `output/{App}-*/{App}/skill-input/distilled/`。  
> 产包 Agent 提示词里只出现包内相对路径，不出现本库路径或「第二大脑」。

## 目录

```
agent-distilled/
├── README.md          # 本说明（人读；可不拷进包）
├── MANIFEST.md        # 来源对照（人读；不给 Agent 追链）
├── shared/            # 四角色共用短文
├── plan/              # plan.spec / plan.pack
├── shell/             # agent.shell
└── h5/                # agent.h5
```

## 规则

1. **本目录 = 投影源**：短、可执行、无包名样板。
2. **禁止放入**：
   - `_sessions/**`、单包会话原文
   - 加工 checklist 编组 A–L
   - 指向 `output/`、兄弟包、绝对脑库路径的内容
   - 「去某某包对照 / 抄已产出」类指引
3. **文风**：Must / Never / Check；单篇建议 ≤80 行。  
   合同级全文仍在流水线 `docs/H5壳*.md`，此处**不重复抄规范**。
4. **维护节奏**：
   - 新踩坑 → 先写/更新 `2_领域/.../pitfalls`（原料）
   - 判定产包 Agent 需要 → **手写提纯**进本目录（禁止 symlink 整篇）
   - 仅加工侧 → 留 checklist，**不进**本目录

## 与闭集分工

| 层 | 内容 | 谁维护 |
|----|------|--------|
| 流水线 `docs/H5壳*.md` → 包根 | 合同 / 硬规范 | 流水线仓 |
| `skill-input/distilled/`（本目录投影） | 提纯 pitfalls / 操作要点 | 本目录 |
| `agent-workspace-focus` | 角色阅读清单 | 流水线生成 |

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/README]]
- 原料区：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 来源表：[[MANIFEST]]
