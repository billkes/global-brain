# h5_shell 远程 URL + Bridge 广场页（流水线规范摘要）

> 2026-07-09 · 策略切换：业务 H5 在线加载；壳内保留 raster 资产；离线非目标。

## 决策锁定

| 项 | 约定 |
|----|------|
| 壳首屏 | `loadRequest(h5EntryUrl)` |
| 线上 URL | `https://test.darin.beauty/{appSlug}/` |
| 业务 H5 | **不**打进 Flutter pubspec |
| 壳资产 | Export frame / mediaServe raster **仍打进包** |
| 广场页 | `#/plaza` · Colophon **Ink bridge tools** 或版本号 2s/5×（真机推荐前者）· 提审包保留 |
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

## 本地调试 pitfalls（20260709 · Hathoo OC）

| 项 | 说明 |
|----|------|
| **现象** | App 长期蓝屏（Launch Veil `#2563EB`）；浏览器 `localhost:8080/` 能打开 |
| **根因** | `python3 -m http.server` 在 `/` 返回**目录列表**，非 `{h5SiteEntry}`；壳 `loadRequest(h5EntryUrl)` 未执行 H5 → 无 `shellReady` |
| **自检** | 浏览器须打开 `http://127.0.0.1:8080/{h5SiteEntry}`（如 `hahv_entry.htm`），见 Splash → Welcome |
| **修复** | dev 登记 `h5EntryUrl` / `h5EntryUrlDev` 写**完整 entry 路径**；或 `h5_site/` 加 `index.html` 跳转 entry |
| **案例** | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC本地调试蓝屏与双击去风味-20260709]] |

## 真机首启网络 + 局域网 dev（20260709 · Hathoo OC）

| 项 | 说明 |
|----|------|
| **现象** | 真机首启弹「允许使用无线数据」时 WebView 已 `loadRequest` 失败，只能手点 Retry |
| **根因** | 授权弹窗期间 `NSURLErrorDataNotAllowed` / 路径未 satisfied；壳无自动重试 |
| **修复** | `NWPathMonitor` + 瞬时错误重试 + `DidBecomeActive` 再拉；未就绪显示 `Waiting for network…` |
| **真机 dev URL** | **禁止 `127.0.0.1`**（指向手机）；写 Mac 局域网 IP，如 `http://192.168.11.74:8080/{h5SiteEntry}` |
| **静态服** | `python3 -m http.server 8080 --bind 0.0.0.0`（在 `h5_site/`） |
| **ATS** | `NSAllowsLocalNetworking` + 可选 `NSExceptionDomains` 写当前 LAN IP |
| **URL 策略** | 壳**只读** `h5EntryUrl`；**不做**真机/模拟器分支；发版前手动改 prod |
| **案例** | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-真机首启网络与局域网调试-20260709]] |

线上 prod URL（`https://test.darin.beauty/{appSlug}/` 或完整 `{h5SiteEntry}`）由部署侧配置；**推荐登记完整 entry 路径**（如 `…/hathoo/hahv_entry.htm`）避免目录 index 缺失。案例：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-H5线上部署与入口切换-20260709]]

## Pitfalls · 真机 Plaza 入口（20260709 · Quiloo + Hathoo）

| 现象 | 根因 | 修复 |
|------|------|------|
| Settings 长按版本号 3s 真机难触发 | 触控区小；`touchend` 时长比较无 `setTimeout`；滚动/抬手中断 | Colophon 增 innocuous 行 `Ink bridge tools` → `#/plaza`；版本区改 `setTimeout` 2s 长按 + 5 连点；扩大 `min-height` 按钮 |
| 自检清单写「隐藏 3s」与实现不一致 | 真机验 Bridge 优先可测性 | 文档可写「Colophon → Ink bridge tools **或** 版本号 2s/5×」；仍禁止 Tab/Hub 外露 |

## Pitfalls · Swift IAPManager 未登记 Plaza SKU（20260710 · Prepoo）

| 现象 | 根因 | 修复 |
|------|------|------|
| Plaza Test Purchase `Product not found`（已用 `test.duckegg.ios`） | `IAPManager.productIds` / StoreKit 查询白名单无 **`311400`**；误用商店首档 `Supply00` 测 Plaza | Plaza 固定 `311400`；Swift `productIds` 同时含 `311400` + `Supply*`；H5 `getIapProduct` 为 311400 配测试入账；**删 App 重装** 后复测 |

案例：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-h5-swift-glass-plaza-iap-20260710]] · 先例 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-测试包名与Plaza内购-20260709]]

## Pitfalls · H5 多步 Wizard 校验（20260709 · Quiloo）

| 现象 | 根因 | 修复 |
|------|------|------|
| 末步 Save 报「未填」但 UI 显示已填 | 仅渲染 `activePane`，末步 DOM 无前几步 input；Save 只读 DOM | Submit 与 Next 一致：**DOM 优先，回退 `store` 字段** |

案例：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Quiloo/cursor-ios-batch-Quiloo-资源清理表单与Plaza入口-20260709]]

## Pitfalls · Plaza 测试后永久隐藏（20260709 · Quiloo）

| 项 | 说明 |
|----|------|
| **时机** | Bridge / IAP 沙箱验通后，提审包须无用户可达入口 |
| **做法** | 删 Settings Colophon 行；删版本号长按/连点绑定；`router.dispatch` 拦截 `#/plaza` → 重定向；`renderPlaza` 可留 monolith 备查 |
| **勿** | 仅 CSS `display:none`（深链仍可进）；勿删 Bridge 实现本身 |
| **案例** | [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Quiloo/cursor-ios-batch-Quiloo-H5UI收尾测试包Plaza下线-20260709]] |

## Pitfalls · H5 多步向导底栏被 sticky 覆盖（20260709 · Quiloo）

| 现象 | 根因 | 修复 |
|------|------|------|
| Compose Back/Next 浮在表单上、note 被挡 | 全局 `.c-pyquy-stickyFoot { position:sticky }` 写在 compose 专用 `--compose` 规则**之后**，覆盖 `position:relative` | compose 用独立 class（如 `composeFoot`）+ `position:fixed`；滚动区单独 `padding-bottom`；**勿复用**会被后段 CSS 盖掉的 modifier |

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-h5-remote-url-plaza-20260709]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-真机首启网络与局域网调试-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-H5线上部署与入口切换-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Quiloo/cursor-ios-batch-Quiloo-H5UI收尾测试包Plaza下线-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-h5-swift-glass-plaza-iap-20260710]] — Prepoo 本地 h5_swift_shell · Glass · IAP · 311400（20260710）
- [[h5-shell-启动闪屏时序-pitfalls-20260707]]
