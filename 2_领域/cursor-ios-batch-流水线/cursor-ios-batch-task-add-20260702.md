# cursor-ios-batch：task add 一键加 N 行（2026-07-02）

## 命令

```bash
python3 -m batch task add --count N --batch-id <batchId>
```

## 流程

飞书可用主题 → pick-theme（Agent 生名 + 产A denylist）→ 仓库地址模板 → fill → audit（自动 rename/refill）→ ready

## Agent 规则

`.cursor/rules/cib-task-add.mdc` — 用户说「往 task 加 N 行」时只跑此命令，禁止手编 CSV。

## 与 run 分工

- **task add + ready** = 全部安全检测
- **run** = 零检查，只开 Phase

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
