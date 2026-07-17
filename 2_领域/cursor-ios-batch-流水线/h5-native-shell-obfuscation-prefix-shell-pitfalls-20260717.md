# h5_swift_shell native 混淆 — `{prefix}_shell/` 未重命名 pitfalls

> **现象**：`build.agent` 后 native shell 预检报缺 `afd_bridge_shell_fh/`（或登记 obfuscated 桥接目录名），磁盘却是 `beydd_shell/` / `ms_bridge_shell_pe/` 等 `{prefix}_shell`。  
> **案例**：Peopio（TEST-0717 · 20260717）；Letioo / Meowio（TEST-0714 · h5-post --fix 路径 · 20260716）。

## 根因

流水线两阶段命名不一致：

1. **`lock.dimensions`**：Swift 模板 `Bridge/` → `{prefix}_shell/`（去 flavor）
2. **`apply_native_shell_obfuscation()`**（build.agent 尾）：只查找并重命名 **`Bridge/`** → ledger 中的 obfuscated 目录（如 `afd_bridge_shell_fh/`）

当 step 7 已执行后，`Bridge/` 不存在，混淆步骤跳过目录重命名，gate 仍按 ledger 校验 obfuscated 路径 → **7 项 hard fail**。

另：模板 `WebBridgeHandler` 可能缺 `readFile` / `writeFile` / `saveImage` / `restorePurchases`，需 Agent 或 h5-post 补齐。

## 修复

| 层 | 动作 |
|----|------|
| **流水线** | `native_shell_obfuscation.py`：`Bridge/` 不存在时，将 `{prefix}_shell/` 重命名为 obfuscated 目录 |
| **单包** | 手工重命名目录 + 补 Handler action + `xcodegen`；或 `./run.sh h5-post output/.../App --fix` |
| **登记** | `本包登记信息.json` → `bridgeCapabilities` 与 Handler 一致 |

## 判定口诀

> build.agent ❌「缺少 Native 桥接目录 `*_bridge_shell_*`」且 ios 下只有 `{prefix}_shell` → 先查 lock 与 obfuscation 是否同一目录名链路。

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 相关：[[h5-shell-动态命名规则v2-pitfalls-20260713]] · [[编组J-命名规则合规/SKILL]]
- 会话：[[1_项目/h5-shell-pipeline/_sessions/Peopio/h5-shell-pipeline-Peopio-build.agent与dev.h5.gate续跑-20260717]] · [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-TEST0714-LetiooMeowio产包收尾与门禁-20260716]]
