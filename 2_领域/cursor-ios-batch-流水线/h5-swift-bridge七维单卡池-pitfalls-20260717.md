# h5_swift_shell Bridge 七维单卡池 — pitfalls

> **现象**：同批多行 `h5_swift_shell` 的 Bridge 七维（webviewEngine / bridgeCallStyle / …）在 `task.csv` 中**完全一致**，被误判为 fill 漏抽或台账错误。  
> **案例**：Peopio + Yeario（TEST-0717，2026-07-17）；历史 Swift 壳批内亦同。

## 根因

`data/decks` 中 `h5_swift_shell` 的 Bridge 牌池 **每维仅 1 张卡**。抽卡 / 复制 / ledger 登记都会得到同一组合；`task fill` 遇 ledger 哈希冲突时也可能直接复用已有七维。

这与 Kit 十一维（多选 + compat matrix）不同。

## 修复（批内差异化正确落点）

| 可差异 | 说明 |
|--------|------|
| **Kit 十一维** | `draw_h5_kit_to_csv(..., force=True, apps=[…])` 或手工赋值；注意 `h5-kit-compat-matrix` 与 ledger 哈希去重 |
| 架构四维 | 状态管理 / 架构 / 命名风格 / 编程风格 |
| interactionTopology | 批内尽量不同卡 |
| 协议风格 · 隐私文件号 | 可人工拉开 |
| **Bridge 七维** | **不要造假维**；接受批内同值 |

校验：`./run.sh task validate`

## 判定口诀

> 截图里 Bridge 列两行一样 → 先问 packType 是否全是 `h5_swift_shell`。是则预期；去对比 Kit / 架构 / topology。

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 相关：[[cursor-ios-batch-h5-kit-deck-十一维-20260707]]
- 会话：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-TEST0717-选题与Bridge单卡台账-20260717]]
