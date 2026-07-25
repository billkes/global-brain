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
7. **静态首屏（20260708 Naiioo）**：`entry.htm` 内联 splash；`onPageStarted` 即可撤 veil，不必等 `shellReady`。
8. **wkwebview 版本（20260708）**：锁定 `3.17.0` + `dependency_overrides`；**禁止** 3.17 调 `setVerticalScrollBarEnabled`；**禁止**随意升到 3.22（`NSNull`/`AuthenticationChallengeResponse` 崩溃）。scrollbar 只靠 H5 baseline CSS。
9. **LaunchVeil 同构 Splash（20260708 Stoioo）**：Veil 须渲染 mark + wordmark + 渐变，不能仅纯色块；否则与 H5 内联 splash 形成「换图」感。
10. **跳过可见 splash 路由（20260708 Stoioo）**：`router.start()` 直跳 `#/welcome`/`#/scripts`；`shellReady` 从首业务页 `afterMount` 单次上报；禁 splash 500ms delay。
11. **hash replaceState 必 dispatch（20260708 Stoioo）**：monolith router `navigate(_, true)` 在 `replaceState` 后必须 `dispatch()`，否则卡 splash。
12. **Welcome 浅色 hero（Naiioo + Stoioo）**：深色烘焙 PNG 须配 `*_welcome_hero_light.png` + `<picture>`；Hero 加 `margin-top: var(--safe-top)` 防灵动岛裁切；**light 须为同构图真实 floral 图**，禁 PIL 几何占位上线（Stoioo 20260708 用户报「图不显示」实为占位图）。
13. **h5_oc_shell 启动四层同色（20260709 Hathoo）**：`LaunchScreen` · `UIWindow.backgroundColor`（`AppDelegate`）· `LaunchVeil` 图/HUD · H5 `/splash` 背景须统一（如 `#FAF5FF`）；**勿只改 storyboard**——`AppDelegate` 若仍 `#2563EB` 会在首帧闪蓝；H5 splash 若仍 `linear-gradient(primary,secondary)` 撤 Veil 后二次换色。
14. **h5_oc LaunchVeil + H5 splash 同构**：Veil 用 `launch_placeholder` 1125×2436；H5 splash 宜透明底 + ambient 氛围（与壳启动图布局一致），禁 splash 场景 `visibility:hidden` ambient 同时又铺满屏品牌渐变。

## 反模式

- `main()` 里 `await warm()` 再 `runApp`（LaunchScreen 已撤、Dart 未画 → 黑屏）
- 仅 `setBackgroundColor` 对齐品牌色但不改时序
- 用 `onPageFinished` 当「首屏可见」
- `AppDelegate` 在 `super.application` **之后**才设 `splashScreenView` 且无自定义 VC
- Hot Restart 验收 pubspec / wkwebview  pin 变更（须 `flutter clean` 冷启动）
- `^3.16.0` 放任解析到 3.22 后崩溃
- LaunchVeil 纯色 ≠ H5 Splash 同构（Stoioo 三段式闪屏）
- `replaceState` 后不 `dispatch()`（monolith hash 路由卡死）
- splash 路由 + 固定 delay 与 inline splash / veil 叠加
- 占位 PNG 脚本覆盖已产真实 hero（须 git 恢复）
- light hero 用 PIL 几何占位充当生产素材（须 AI/设计同构图 floral）
- 仅改 LaunchScreen.storyboard 不改 `AppDelegate` window 色（h5_oc 首帧闪蓝）
- H5 `/splash` 满屏 primary 渐变 + 隐藏 ambient（撤 Veil 后二次换色）

## UILaunchScreen UIImageName 四边留白（h5_oc · Hathoo + Prepoo）

| 项 | 说明 |
|----|------|
| **现象** | 冷启动品牌启动图四周露 `LaunchBackground` 色边（letterbox） |
| **根因** | `Info.plist` `UILaunchScreen` 的 `UIImageName` 由系统**居中等比**展示，非 `scaleToFill`；与 LaunchVeil 的 `scaleAspectFill` 行为不一致 |
| **修复** | 系统层仅保留 `UIColorName` 全屏底色；品牌图交给 **LaunchVeil** `scaleToFill`（或 `scaleAspectFill` + 满幅资产）；`UIWindow` / Veil / 底色与图顶色统一 |
| **案例** | Prepoo 20260710 · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-git保存启动图广场音频-20260710]] · Hathoo [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-logo启动图与启动色统一-20260709]] |

## h5_swift_shell shellReady（UIKit WebViewController · Prepoo）

| 项 | 说明 |
|----|------|
| **现象** | Swift `WKWebView` 壳 `didFinish` 即撤 loading HUD，H5 `/splash` 未绘制 → 闪白/换图 |
| **根因** | 与 Flutter/OC 壳相同：`onPageFinished` ≠ 首屏已合成 |
| **修复** | `LaunchVeil` 用 `launch_placeholder` 同图续接；`WebBridgeHandler` 处理 `shellReady`；H5 双 rAF 上报；`didFinish` 仅注入 bridge + 4s fallback |
| **案例** | Prepoo `WebViewController.swift` 20260710 · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-iOS-logo启动图-shellReady-20260710]] |

## h5_swift_shell LaunchVeil 与 UILaunchScreen 缩放一致（Meowio · 20260717）

| 项 | 说明 |
|----|------|
| **现象 A** | 冷启动 Logo **先大后小**（两帧不同尺寸） |
| **根因 A** | 系统 `UILaunchScreen` `UIImageName` 居中等比 + Veil `scaleAspectFill` 裁切放大；或 imageset 误标 `1x`（1125×2436 像素） |
| **修复 A** | Veil 改 **`scaleAspectFit`** · imageset **`@3x`** · `LaunchBackground` / Window 底色与图一致 · 两层同缩放 |
| **现象 B** | 修 A 后 Logo **仍偏小**、上下大留白 |
| **根因 B** | **非设备比例问题**（如 16 Plus 与 1125×2436 比 ~1.147× 可铺满）；是 PNG **画布内** Logo 仅占 ~25% 高度 |
| **修复 B** | 重制/裁切放大内容区至 1125×2436；prompt 要求 hero ~70% 宽、minimal margin；禁仅改 Veil 为 fill（会复现 A） |
| **boot-brand** | `design_assets/boot-brand/` **不进 Xcode**；须 cp 至 `Assets.xcassets` + `ios/{App}/assets/kr_raster_vault_mv/` |
| **案例** | [[1_项目/h5-shell-pipeline/_sessions/Meowio/h5-shell-pipeline-Meowio-H5商店Native启动资源-20260717]] |

## Agent 品牌资产尺寸 canon（h5_shell 通用）

| 资产 | 像素 | 体积目标 | 后处理 |
|------|------|----------|--------|
| App Icon | 1024×1024 | <300KB | `pngquant` · 去 alpha |
| launch_placeholder | **1125×2436** | ~200KB | AI `9:16` 常为 1024×1536 → `cover crop` 至 1125×2436 · 禁拉伸 |

## 流水线（已并入 20260707）

- `docs/H5壳启动闪屏规范.md` + 三份静态模板（VC / AppDelegate / LaunchVeil）
- `phase_h5_shell_*` / `phase_h5_implementer` / `phase_h5_kit_block`：启动硬约束与 `shellReady`
- `h5_bundle_gate` soft：`setTimeout(boot,` · splash `shellReady` · Flutter LaunchVeil/VC 校验

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-home与启动闪屏-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-retry-slot-与-render-拆分-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell启动优化与wkwebview兼容-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-h5-shell启动体验与浅色Welcome-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-welcome-hero-light素材-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-logo启动图与启动色统一-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-git保存启动图广场音频-20260710]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-iOS-logo启动图-shellReady-20260710]]
