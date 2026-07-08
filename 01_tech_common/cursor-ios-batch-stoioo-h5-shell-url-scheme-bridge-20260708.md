# Stoioo h5_shell — URL scheme Bridge + shelf 版本约束（20260708）

> Stoioo P2-Shell 首包落地复盘。

## Bridge 七维：URL scheme intercept

| 项 | 实现 |
|----|------|
| H5 调用 | `window.location='app://action?method=…&args=…&callbackId=…'` |
| 壳拦截 | `NavigationDelegate.onNavigationRequest` → `prevent` |
| 注入时机 | `onPageStarted` 注入 `rvszpNative` polyfill（非 JavascriptChannel） |
| 回调 | `runJavaScript(window.callbacks[id]({method,args,error}))` |
| 信封 | `method+args split fields` |
| 错误码 | `E101`–`E108` 短前缀 |

**勿混用**：同包若 CSV 抽到 URL scheme，勿抄 Naiioo 的 `addJavaScriptChannel` 方案。

## shelf 依赖

- `shelf: ^1.4.2` 与当前 Flutter SDK（`collection 1.18.0`）冲突。
- 本包锁定 **`shelf: ^1.4.1`** + `shelf_static: ^1.1.3`；`createStaticHandler(docDir.path)` 服务 Documents 媒体。

## 启动闪屏

- `runApp` 立即；`RvVaultBootRvArcZp.rvWarmVaultZp` 在 `initState` 异步。
- `RvLaunchVeilRvArcZp` 色值 `#0A0E14` 对齐 LaunchScreen + H5 首帧。
- `shellReady` 经 URL scheme 上报后撤 veil（双 rAF 在 entry placeholder）。

## 导航

- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
