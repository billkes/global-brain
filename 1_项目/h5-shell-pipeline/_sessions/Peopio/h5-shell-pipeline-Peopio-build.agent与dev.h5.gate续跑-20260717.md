# Peopio — build.agent 续跑 · dev.h5.gate 硬拦修复

> 日期：2026-07-17  
> 包：`output/Peopio-Swift/Peopio` · batch TEST-0717 · `h5_swift_shell`  
> 主题：见面速览备忘档案（人际小档案）

## 背景

用户在 Meowio H5 dev 终端日志中附带 Peopio 流水线多次失败记录。Meowio 侧 Vite 语法错误与本包无关；本笔记只沉淀 **Peopio TEST-0717 产包续跑**。

## 流水线断点历程

| 步骤 | 结果 | 说明 |
|------|------|------|
| 1–8 prepare…preview.tabs | ✅ | 首次跑 1–8 后报「Plan 未完成」（preview 步本身 ✅） |
| 9 build.agent（第 1 次） | ❌ | native shell 预检：缺 Bridge token · 缺 `afd_bridge_shell_fh/` |
| 9 build.agent（第 2 次） | ✅ | Agent 小修 + 本地 native 已补 |
| 10 plan.gate | ✅ | repair 补 `themeAngle`；多软警告续跑 |
| 11 dev.h5.build | ✅ | scaffold 同步 Welcome/Plaza 等 |
| 12 dev.h5.gate | ❌ → **代码已修** | 见下表；本地 gate 复验 **0 hard** |
| 13–15 | 未跑 | git.plan · native.check · git.dev |

## 根因 1：build.agent 后 native 预检失败

**现象**

- 缺少 Bridge/host token：`readFile` / `writeFile` / `saveImage` / `restorePurchases`
- Gate 期望目录 `afd_bridge_shell_fh/`，磁盘为 `beydd_shell/`

**根因**

1. `lock.dimensions` 已将 `Bridge/` 重命名为 `{prefix}_shell/`（Peopio → `beydd_shell/`）
2. `apply_native_shell_obfuscation()` 只处理仍存在 `Bridge/` 的路径，未覆盖已存在的 `{prefix}_shell/`
3. 模板 `WebBridgeHandler` 默认不含上述 4 个 action

**修复（Peopio 工作区）**

- `beydd_shell/` → `afd_bridge_shell_fh/`
- `WebBridgeHandler`：补 readFile / writeFile / saveImage / restorePurchases（经 FileVault）
- `IAPManager`：补 `restorePurchases()`
- `本包登记信息.json`：`bridgeCapabilities` 增上述 action
- `xcodegen generate`

**修复（流水线防复发）**

- `scripts/batch/native_shell_obfuscation.py`：`Bridge/` 不存在时，将 `{prefix}_shell/` 重命名为 obfuscated 目录
- 测试：`scripts/batch/tests/test_native_shell_obfuscation.py`（2 passed）

## 根因 2：dev.h5.gate 硬失败项

| Gate | 修复 |
|------|------|
| `LEGAL_VIEW_MODE` | Settings：`openLegal` 改本地 `legalDoc` + `LegalOverlay`；移除 `/legal` 路由 |
| `PeopleView` layout | `page-shell` → `page-stack` |
| `buildDefaultPlans()` | `defaultSeed.ts` 新增导出 |
| Preview markers | Hub / Runs / Settings 补 `home-hero`、`pick-row`、`settings-top` 等 class |
| Hub KPI 契约 | `HubView.vue` 显式引用 `deriveHubKpis` |
| 字体 ≥12px | `page-kit.css` 正文 `<12px` 提升到 12px |

**本地复验**（`PYTHONPATH=scripts`）

```bash
# collect preview / legal / seed / stack / ux gate → HARD: 0
npm run build  # Peopio/h5 ✅
```

## 下一步（操作者）

```bash
./run.sh  → Peopio → [3] 从失败步骤继续
```

预期从 step 12 `dev.h5.gate` 通过，续跑 13–15。

## 关联文件

- `h5/src/router/index.ts` — 移除 `/legal`
- `h5/src/views/SettingsView.vue` + `.logic.ts` — modal legal
- `h5/src/views/HubView.vue` / `RunsView.vue` / `PeopleView.vue`
- `h5/src/store/defaultSeed.ts` — `buildDefaultPlans()`
- `scripts/batch/native_shell_obfuscation.py`

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 跨包 native 混淆：[[2_领域/cursor-ios-batch-流水线/h5-native-shell-obfuscation-prefix-shell-pitfalls-20260717]]
- 跨包 TEST-0717：[[_cross/h5-shell-pipeline-TEST0717-选题与Bridge单卡台账-20260717]]
- 对照：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]]
