# h5_shell 启动闪屏时序 pitfalls（20260707）

> 来源：Pawioo 首包冷启动双闪（黑+白）→ 剩一次黑 → A+B+C+D 根治。

## 现象

- 启动时闪黑、闪白，或 LaunchScreen 橙屏后接一帧黑再进 H5。

## 根因（勿用「统一改色」糊弄）

| 层 | 说明 |
|----|------|
| 原生交接 | iOS 撤 LaunchScreen 后 FlutterViewController 首帧未出，透明层露 `UIWindow` 黑底 |
| 双首屏 | Flutter loading gate + H5 splash 两次占位 |
| Bridge 时序 | `onPageFinished` 后 `runJavaScript` 注入 + `setTimeout(boot,500)` → 空白 WebView |
| WKWebView | `loadFlutterAsset` 在 `WebViewWidget` 挂载前完成 ≠ 首帧已合成 |
| 信号语义 | `onPageFinished` ≠ H5 DOM 已绘制 splash |

## 推荐架构（h5_shell）

1. **Flutter 零 loading gate**：`runApp` 立即执行；预热放 `initState` 或 `PaaowVaultBoot.warm()` 异步。
2. **Launch 续接**：`PaaowLaunchVeil` 与 LaunchScreen 同色，盖在 WebView 上直到 H5 就绪。
3. **iOS**：自定义 `FlutterViewController` 在 `loadView` 设 `splashScreenView`；`window.backgroundColor = .clear`。
4. **Bridge**：`addJavaScriptChannel` 在 `loadFlutterAsset` **之前**；entry head 内联 `paaowNative`；禁止 `setTimeout(boot)`。
5. **就绪信号**：H5 splash `双 requestAnimationFrame` 后 `bridge.call('shellReady')`；Flutter 收到后再撤 `LaunchVeil`。
6. **WebView 挂载**：撤遮罩前至少等 `WebViewWidget` 挂载后一帧（`_allowReveal`）。

## 反模式

- `main()` 里 `await warm()` 再 `runApp`（LaunchScreen 已撤、Dart 未画 → 黑屏）
- 仅 `setBackgroundColor` 对齐品牌色但不改时序
- 用 `onPageFinished` 当「首屏可见」
- `AppDelegate` 在 `super.application` **之后**才设 `splashScreenView` 且无自定义 VC

## 流水线待补（backlog）

- `phase_h5_shell_block`：mandatory `PaaowFlutterViewController` 模板 / `shellReady` Bridge action
- scaffold 生成：`LaunchVeil` + `vault_boot` 预热模式
- gate：`entry.htm` 禁止 `setTimeout(boot,`；vault 含 splash 路由时必须调 `shellReady`

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/Pawioo/cursor-ios-batch-Pawioo-h5-home与启动闪屏-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-retry-slot-与-render-拆分-pitfalls-20260707]]
