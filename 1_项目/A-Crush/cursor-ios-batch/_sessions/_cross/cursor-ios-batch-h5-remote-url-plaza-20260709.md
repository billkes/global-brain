# cursor-ios-batch · H5 远程 URL 流水线改造 + Hathoo/Quiloo 原生壳

> 2026-07-09 · 会话：策略拍板 → 流水线改造 → task 切 OC/Swift

## 背景

带壳 H5 包改为**在线 URL 首屏**；业务 H5 人工部署；壳内仍打 raster 资产；Bridge 能力经**隐藏广场页**在模拟器验证。

## 拍板决策（已定）

| # | 决策 |
|---|------|
| 广场页 | 提审包保留，Settings **长按版本号 3s** 进 `#/plaza` |
| 业务 H5 | **不**打进 Flutter pubspec |
| 离线 | **不考虑**；无网 = Retry |
| 壳资产 | Export frame 等 raster **仍打进包** |
| 首屏 | LaunchScreen **1125×2436 占位图** → LaunchVeil → `loadRequest(h5EntryUrl)` → `shellReady` |
| 线上 URL | `https://test.darin.beauty/{appSlug}/` |

## A-Crush 代码改动（5 commit · billkes/release/2.0.0）

1. `h5_site_paths.py` + gate / legal / Phase1 登记
2. 文档：`H5壳Flutter产品要求` · 启动闪屏 · **广场页** · 自检 · 去风味
3. Prompts + `bridge_plaza` kit + LaunchVeil 占位图模板
4. **task.csv**：Hathoo → `h5_oc_shell` + `Hathoo-OC.git`；Quiloo → `h5_swift_shell` + `Quiloo-Swift.git`
5. batch-runs / deck 台账

## task.csv（当前）

| 包 | 应用类型 | 仓库 | 产出目录 |
|----|----------|------|----------|
| Hathoo | `h5_oc_shell` | `Hathoo-OC.git` | `output/Hathoo-OC/Hathoo/` |
| Quiloo | `h5_swift_shell` | `Quiloo-Swift.git` | `output/Quiloo-Swift/Quiloo/` |

- 已删除旧 Flutter 产出 `output/Hathoo-H5/`（不再续测 Hathoo Flutter 壳）
- 仓库名与壳类型对齐：`{App}-OC.git` / `{App}-Swift.git`
- 注释行尾 `,,,,` 为表格软件导出痕迹，解析器跳过 `#` 行，不影响运行

## 登记字段（本包登记信息.json 新增）

`appSlug` · `h5EntryUrl` · `h5EntryUrlDev` · `h5EntryUrlProd` · `h5SiteRoot` · `h5SiteEntry` · `launchPlaceholderAsset`

## 人工门（产包后）

1. H5 站点部署到 prod URL  
2. 壳 `h5EntryUrl` 切线上  
3. 模拟器 plaza 验 Bridge  

## 小测

- `test_h5_site_paths.py` · `test_h5_bundle_gate` 等 36 项通过

## 导航

- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
