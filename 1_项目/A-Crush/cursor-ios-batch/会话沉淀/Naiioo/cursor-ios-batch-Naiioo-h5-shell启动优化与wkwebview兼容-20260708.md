# Naiioo：h5_shell 启动优化与 wkwebview 版本兼容（20260708）

> 包路径：`output/Naiioo-H5/Naiioo/` · `h5_shell`

## 现象

1. 冷启动长时间白/黑屏，LaunchVeil 盖住 WebView 内已有静态 splash。
2. 短暂看到 H5 后闪 `Unable to load content`（Flutter Retry）。
3. `webview_flutter_wkwebview 3.22` → `NSNull` 强转 `AuthenticationChallengeResponse` 崩溃。
4. 锁定 `3.17.0` 后 → `setVerticalScrollBarEnabled` `UnimplementedError` → `loadFlutterAsset` 失败 → 黑屏。
5. Hot Restart 仍跑旧 Dart，日志行号与源码不一致。

## 根因链

| 层 | 根因 |
|----|------|
| 时序 | LaunchVeil 等 `shellReady`；boot 被 `Promise.all(preloadExportFrame…)` 阻塞首屏 |
| 首屏 | WebView 静态 splash 在 `entry.htm`，但被 Flutter veil 完全遮挡 |
| 插件 | **3.22**：认证挑战 Pigeon `NSNull` 崩溃；**3.17**：无 scrollbar API |
| 壳代码 | 曾调用 `setVerticalScrollBarEnabled`（仅 3.18+）；`onHttpAuthRequest: onCancel` 易误伤 |
| 构建 | Hot Restart 不等价冷启动；`flutter clean` 后 pub 曾解析回 3.22 |

## 修复摘要

### H5

- `zsnar_entry.htm`：内联静态 splash + `c-zsnar-spinner--sm`
- `zsnar_core.js`：`startApp()` 立即执行；`preloadExportFrame` 后台；`scheduleEarlyBoot`；dispatch 已有 splash 跳过重绘
- `zsnar_baseline.css`：splash loader、spinner--sm、`prefers-reduced-motion`

### Flutter / iOS

- `ZsnarLaunchzsVeil`：渐变 + logo + spinner（深浅主题）
- `onPageStarted` 提前 `_revealzsWebView`；主帧错误过滤 `-999` 与首屏成功后误报
- 移除 scrollbar API；`dependency_overrides: webview_flutter_wkwebview: 3.17.0`
- `ZsnarFlutterViewController`：延迟 350ms 清原生 LaunchScreen
- `LaunchScreen.storyboard`：`systemBackgroundColor`

## wkwebview 版本矩阵（本包）

| 版本 | 风险 |
|------|------|
| **3.17.0**（当前锁定） | 无 scrollbar API；无 NSNull 崩溃（实测可用） |
| 3.22+ | `AuthenticationChallengeResponse` NSNull 崩溃 |
| 3.18+ | 有 scrollbar API，但有崩溃风险 |

**铁则**：scrollbar 靠 H5 baseline `::-webkit-scrollbar { display: none }`；禁止为 scrollbar 升 3.22。

## 验收

```bash
flutter clean && flutter pub get && flutter run
```

- 日志应有：`loading … (wkwebview 3.17 path)`、`loadFlutterAsset complete`、`reveal WebView: page-started`
- 禁止：`setVerticalScrollBarEnabled`、`NSNull`、`inject H5 scripts from rootBundle`（旧逻辑）
- 杀进程冷启动；勿仅靠 Hot Restart 验 pubspec/asset 变更

## Git 提交（6）

1. `fix(shell)` — vault_dock + pubspec + LaunchScreen + FlutterVC
2. `fix(ios)` — ZsnarWebViewDeflavor
3. `feat(h5-shell)` — entry + core + render + baseline + marks
4. `feat(assets)` — seed 图 + image_prompts
5. `refactor(bridge)` — nova safeArea
6. `chore(demo)` — demo_mock

## 反模式

- `^3.16.0` 放任解析到 3.22
- 3.17 壳里调 `setVerticalScrollBarEnabled`
- 只靠 `shellReady` 才撤 veil（静态 splash 已就绪）
- Hot Restart 判断 asset/插件修复是否生效

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell启动与主题-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
