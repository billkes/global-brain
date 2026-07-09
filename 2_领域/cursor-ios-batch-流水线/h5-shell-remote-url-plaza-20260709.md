# h5_shell 远程 URL + Bridge 广场页（流水线规范摘要）

> 2026-07-09 · 策略切换：业务 H5 在线加载；壳内保留 raster 资产；离线非目标。

## 决策锁定

| 项 | 约定 |
|----|------|
| 壳首屏 | `loadRequest(h5EntryUrl)` |
| 线上 URL | `https://test.darin.beauty/{appSlug}/` |
| 业务 H5 | **不**打进 Flutter pubspec |
| 壳资产 | Export frame / mediaServe raster **仍打进包** |
| 广场页 | `#/plaza` · Settings **长按版本号 3s** · 提审包保留 |
| LaunchScreen | **1125×2436 占位图**；真实启动页 out of scope |
| 离线 | **不考虑**；无网 = Retry |

## 时序（不变骨架）

```
LaunchScreen(占位图) → LaunchVeil(同图) → loadRequest(h5EntryUrl)
→ 远程 splash → shellReady → 撤 Veil → Welcome → SPA
```

## 登记字段（本包登记信息.json）

`appSlug` · `h5EntryUrl` · `h5EntryUrlDev` · `h5EntryUrlProd` · `h5SiteRoot` · `h5SiteEntry` · `launchPlaceholderAsset` · `h5VaultPattern` …

## 代码入口

- `scripts/batch/h5_site_paths.py` — URL/slug/site root 解析
- `scripts/batch/h5_bundle_gate.py` — 软 Gate（plaza / loadRequest / 禁 pubspec 声明 h5_site）
- `docs/H5壳广场页规范.md` · `component_kit/shell/bridge_plaza.md`

## 人工门

1. H5 部署到 prod URL  
2. 壳切 `h5EntryUrl`  
3. 模拟器 plaza 验 Bridge  

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-h5-remote-url-plaza-20260709]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[h5-shell-启动闪屏时序-pitfalls-20260707]]
