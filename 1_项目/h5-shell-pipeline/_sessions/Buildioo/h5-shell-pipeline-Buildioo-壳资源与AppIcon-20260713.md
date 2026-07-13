# Buildioo — 壳配图占位与 AppIcon 生成路径（2026-07-13）

> 批次 TEST-0714 · `h5_swift_shell` · 产出 `output/Buildioo-Swift/Buildioo/`

## 背景

产包前排查 `assets/bundled_vault_bn/qebut_panel_retry_offline.png` 含义，并确认新流水线是否拷贝默认 logo。

## 1. `bundled_vault_bn` 占位图

| 项 | 值 |
|----|-----|
| 文件 | `assets/bundled_vault_bn/qebut_panel_retry_offline.png` |
| slot | `retry_illustration` |
| role | `retry_error` |
| 尺寸 | 320×240 |
| 前缀 `qebut` | 来自 `本包维度锁.json` → `namingObfuscationRule.dartCodePrefix` |
| 目录 `bundled_vault_bn` | `assetLayout: assets_prefix_bundled` 混淆资源根 |

**作用**：WebView 加载失败 / 离线时，重试面板上的插图；配合英文 Retry 按钮重新 `loadRequest`。

**来源**：`lock.dimensions` 阶段由 `build_h5_shell_retry_slots` + `fill_visual_lock_assets` 写入 PLACEHOLDER PNG 与 `image_prompts.md/json`。真实图由下游 Agent 按 manifest 替换。

**当前状态**（会话时）：`build.agent` 未跑；仅有占位图属正常。

## 2. 默认 AppIcon / Logo

### 设计意图（已确认）

**不走** `xcode_delivery.apply_default_app_icon` 拷贝路径；**产包后由 Agent 生成** App Icon。

### 流水线分工

| 阶段 | 行为 |
|------|------|
| `lock.dimensions` | 工程骨架 + shell 配图占位 + `image_prompts` manifest |
| `build.agent` / `generate-assets` | Agent 生成真实 raster（含 AppIcon 1024×1024） |

### 代码现状

- `scripts/batch/xcode_delivery.py` 仍保留 `apply_default_app_icon`（继承自 A-Crush Flutter 路径）
- 触发条件：存在 `ios/` 且 `data/static/default-app-icon.png` 存在
- **h5-shell-pipeline 未迁移** `default-app-icon.png` → 即使 Flutter 路径也会跳过
- **`h5_swift_shell` / `h5_oc_shell`**：`native.check` 不调用 `_apply_xcode_delivery`

### Swift 模板

- `AppIcon.appiconset/Contents.json` 引用 `AppIcon.png`，**模板内无默认 PNG**（故意留空）
- OC 模板例外：自带 `AppIcon-1024.png`

## 3. Buildioo 包状态（会话时）

- `pack_type`: `h5_swift_shell`
- 已完成：`prepare.context` · `skill.design` · `skill.adapt` · `lock.dimensions`
- 待执行：`build.agent` → logo 与 retry 真实图均未生成

## 结论

1. `bundled_vault_bn` 下图是 **WebView 重试面板占位插图**，非 logo。
2. **App Icon 不由流水线预拷贝**；等 `build.agent` 或 `batch generate-assets` Agent 写入 `AppIcon.appiconset/`。
3. `xcode_delivery` 默认 logo 拷贝为 **遗留 Flutter 逻辑**，非 H5 Swift 壳主路径。

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Buildioo]]
- 领域：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]]
