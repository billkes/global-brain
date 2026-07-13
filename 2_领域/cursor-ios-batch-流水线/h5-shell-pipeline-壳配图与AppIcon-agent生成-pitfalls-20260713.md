# h5-shell-pipeline 壳配图与 AppIcon Agent 生成（pitfalls · 2026-07-13）

> 跨包共性：新仓 H5 壳资源分工 · 勿误判为缺 logo 拷贝 bug。

## 壳 raster 占位（retry_illustration）

| 项 | 说明 |
|----|------|
| **登记** | `本包资源布局.json` → `assetSlots[].slot = retry_illustration` |
| **路径** | `{混淆 assetRoot}/{prefix}_panel_retry_offline.png`（如 `bundled_vault_bn/qebut_panel_retry_offline.png`） |
| **流水线** | `lock.dimensions` 写 PLACEHOLDER + `image_prompts.md/json` |
| **成品** | Agent 按 manifest 覆盖同路径 PNG |
| **用途** | WebView 加载失败 / 离线重试面板插图（非 App Icon） |

相关：[[h5-shell-retry-slot-与-render-拆分-pitfalls-20260707]]

## App Icon / Logo

| 误区 | 事实 |
|------|------|
| 新仓应拷贝 `default-app-icon.png` | **否** — 设计为 Agent 产包后生成 |
| Swift 模板缺 `AppIcon.png` 是 bug | **否** — 模板只留 `Contents.json`，故意空槽 |
| `xcode_delivery.apply_default_app_icon` 负责 H5 Swift | **否** — 仅 Flutter `dev.pubget/analyze` 路径；且新仓无源文件 |

### 按包类型

| pack_type | AppIcon 来源 |
|-----------|--------------|
| `h5_swift_shell` | Agent → `AppIcon.appiconset/AppIcon.png`（1024×1024） |
| `h5_oc_shell` | 模板自带 `AppIcon-1024.png`；可 Agent 替换 |
| `h5_shell` / `h5_flutter_shell` | Agent + `image_prompts`；`xcode_delivery` 拷贝为遗留（新仓缺源则跳过） |

### 自检

- [ ] `lock.dimensions` 后 retry 占位存在且 `image_prompts` 有条目
- [ ] `build.agent` 或 `generate-assets` 后 `AppIcon.png` 已写入且非 PLACEHOLDER 水印
- [ ] 勿为 Swift 壳补 `default-app-icon.png` 拷贝逻辑当作主路径

## 案例

- Buildioo TEST-0714：[[1_项目/h5-shell-pipeline/_sessions/Buildioo/h5-shell-pipeline-Buildioo-壳资源与AppIcon-20260713]]

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
