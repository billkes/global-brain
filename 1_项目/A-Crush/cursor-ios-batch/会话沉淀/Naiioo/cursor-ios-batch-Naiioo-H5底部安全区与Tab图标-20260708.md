# Naiioo · H5 底部安全区与 Tab 图标修复

> 日期：2026-07-08 · 包：Naiioo（h5_shell）· 产出：`output/Naiioo-H5`

## 现象

1. 底部 Tab 导航栏贴 Home Indicator，无合理底部留白
2. Tab 图标不可见（`<use href="#zsnar-mark-*">` 无 symbol 可引用）
3. 用户反馈「H5 都没对底部安全距离防范」——全页 fixed 底栏 / footer / Welcome CTA 均受影响

## 根因

| 项 | 说明 |
|----|------|
| `env(safe-area-inset-*)` | Flutter 全屏 WKWebView 内恒为 0，CSS 写了 `--safe-bottom: env(...)` 等于无效 |
| 注入时序 | `zsnar_entry.htm` 在 Native 注入前 boot + dispatch，首屏已按 inset=0 布局 |
| Tab 图标 | `fetch('zsnar_marks.svg')` 异步且晚于 dispatch；asset 协议下易失败 |
| JS 覆盖 | `padding-bottom:100px/120px` 内联样式覆盖 `.c-zsnar-page--sub` 的 safe 计算 |

复用 [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §1（Pawioo 已沉淀）。

## 修复

### H5

- `applySafeArea()` 写 `--safe-*`；boot 顺序：`getDeviceInfo` → `applySafeArea` → `loadMarksSvg` → `dispatch`
- `mark()` 改内联 SVG path（`MARKS` 表），不依赖外部 sprite
- `zsnar_baseline.css`：TabBar / footer-pinned / sheet / welcome / splash / page padding 统一 `calc(... + var(--safe-bottom) + 留白)`
- `zsnar_entry.htm`：移除 inline boot，改由 Flutter `onPageFinished` 注入 safe area 后再 boot

### Flutter

- `readzsSafeAreaInsets()`：`max(padding, viewPadding)`（勿只用 padding）
- `_injectzsSafeArea()`：页面 load 完成后 JS 注入 CSS 变量，再 `ZsnarKit.trigger.boot()`
- 启动闪屏：`ZsnarFlutterViewController` 在 `viewDidAppear` / `viewDidLayoutSubviews` 清除 `splashScreenView`
- `main.dart`：`ThemeMode.system` + 深浅色 scaffold 与 LaunchVeil 对齐

### 同批 UI 差异化（独立 commit）

- Welcome → Salon Ledger Consent Pass（票据式协议入口）
- Legal → Docket 视觉层级（`zsnar_render.js`）
- 浅色 hero：`zsnar_welcome_hero_light.png` + 视觉锁 slot

## Git 提交（Naiioo-H5）

| commit | 说明 |
|--------|------|
| `42aa08b` | fix(h5-shell): WebView 底部安全区 Native 注入与 Tab 图标修复 |
| `3169836` | feat(h5-ui): Welcome Consent Pass 与 Legal Docket 差异化 |
| `12a940b` | fix(flutter-ios): 启动闪屏交接、深浅色主题与 Xcode 工程同步 |

资源压缩已在同日前序 commit：`6391952` / `4fbe99d`。

## 真机验收 Checklist

- [ ] Tab 三项图标可见，激活态 primary 色
- [ ] Tab / footer-pinned / Welcome CTA 距 Home Indicator ≥ 系统 inset
- [ ] Settings（无 Tab）fullscreen 页底留白正常
- [ ] Coin Store sheet 底 Close 不被 indicator 遮挡

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
