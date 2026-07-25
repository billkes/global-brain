# Stoioo：h5_shell 启动体验合并与浅色 Welcome Hero（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · `h5_shell` · 德国人 persona · 剧本杀人数适配主题。

## 背景

延续 Naiioo 踩坑复盘，对 Stoioo 做预防性修复与启动体验迭代。会话链：Naiioo 问题清单 → Stoioo 防范计划 → 批量 bug 修复 → 启动卡 splash → 路由/主题修复 → 三段式闪屏合并。

## 现象

1. 冷启动卡在 Splash，或 `#/splash` 路由不前进。
2. 修复可进入后，启动仍呈 **三段式**：纯白 LaunchScreen → 浅色底 + 深色 splash mark → Welcome 仍用深色 floral hero（浅色系统下不协调）。
3. Welcome hero 顶部被灵动岛裁切。

## 根因链

| 序号 | 层 | 根因 |
|------|-----|------|
| 1 | H5 路由 | `router.navigate(hash, true)` 仅 `history.replaceState`，未 `dispatch()` → UI 不刷新 |
| 2 | 启动时序 | Flutter `LaunchVeil` 纯色块 ≠ H5 Splash 渐变+mark；H5 另走 `#/splash` + 500ms `setTimeout` → 双首屏叠加 |
| 3 | 静态首屏 | `#rvszp-root` 空，WebView 首帧解析前露底 |
| 4 | 主题 | `main.dart` 曾硬编码 dark；H5 `:root` 写错 `:::root`；Welcome hero 仅深色位图 |
| 5 | 布局 | `.c-rvszp-welcome__hero` 40vh 顶到安全区，`clip-path` 不避让 `--safe-top` |
| 6 | 素材 | CSS `filter`/token 无法把深色 floral PNG 变浅；须独立 light 资产 + `<picture>` |

## 修复摘要

### 启动链路（合并为一段 Splash → Welcome）

- **`rvszp_entry.htm`**
  - `#rvszp-root` 内联静态 Splash HTML（解析即绘，不等 JS boot）
  - `router.start()` 冷启动跳过 `#/splash`，直接 `#/welcome` 或 `#/scripts`（读 `store.welcome`）
  - `notifyShellReady()` 单次上报；从 Welcome/Scripts `afterMount` 双 rAF 触发
  - 移除 splash 500ms 延迟；保留 splash 路由供深链，进入后立即 replace 到 welcome/scripts
- **`RvLaunchVeilRvArcZp`**
  - 由纯色 `ColoredBox` 改为与 H5 一致的渐变 + `rvszp_splash_mark.png` + wordmark + accent 线
  - 浅色/深色渐变分别对齐 H5 `@media (prefers-color-scheme)`
- **`RvszpFlutterViewController.swift`**
  - `viewDidAppear` / `viewDidLayoutSubviews` 清除 `splashScreenView`（对齐 Naiioo）
- **`LaunchScreen.storyboard`**
  - 背景色对齐 `#F8FAFC` 渐变顶色
- **`rv_vault_host_rv_arc_zp.dart`**
  - `onPageStarted` → `rvRevealEarlyZp()`；非致命 main frame 错误过滤（含 -999）

### 系统主题

- `main.dart`：`ThemeMode.system` + light/dark `ThemeData`
- H5 `:root` 浅色 token + `@media (prefers-color-scheme: dark)` 深色 token
- Splash 渐变分深浅两套 CSS

### Welcome 浅色 Hero + 安全区

- 新增 `rvszp_welcome_hero_light.png`（占位；深色 hero 115KB 真实图 **勿** 被 `_gen_rvszp_pngs.py` 覆盖）
- `renderWelcome()` 使用 `<picture>`：默认 light PNG，dark 用原 hero
- Hero CSS：`margin-top: var(--safe-top)`；`height: calc(40vh - var(--safe-top))`
- `本包视觉锁.json` 登记 `welcome_hero_light` slot

### 其它本会话已做修复（防范 Naiioo 问题）

| 项 | 文件 | 要点 |
|----|------|------|
| CSS 变量 | `rvszp_entry.htm` | `:::root` → `:root` |
| Toast / Skeleton / Search / 日期 locale | `rvszp_entry.htm` | 英文日期、debounce 搜索、两阶段 skeleton |
| Export | entry + bridge | `writeFile` + `saveImageToAlbum`；`s.id` → `p.sessionId` |
| IAP | bridge | H5 传 `coins`；移除固定 catalog 查表 |
| WKWebView | pubspec | 锁定 `webview_flutter_wkwebview: 3.17.0` |
| 键盘 accessory | `RvszpWebViewDeflavor.swift` | strip + 禁双击缩放 |
| 语音播放 | bridge | `playAndRecord` session + `DeviceFileSource` mime |

## 验收

- `flutter clean && flutter run` 冷启动（禁 Hot Restart 验 asset/启动）
- 预期：**LaunchScreen / LaunchVeil（同一套 Splash 视觉）→ Welcome**；老用户直达 Scripts
- 系统浅色：Welcome 白底 + light hero；深色：dark token + 原 hero
- Hero 不被灵动岛裁切
- 无 splash 卡死、无 Retry 误触

## 反模式（本包教训）

- `history.replaceState` 后不 `dispatch()`（hash 路由 monolith 必查）
- LaunchVeil 仅改背景色、不与 H5 Splash 同构 → 用户感知「换图」
- 保留可见 `#/splash` + 固定 delay → 与 inline splash / veil 三帧叠加
- 对已有真实 hero 跑占位生成脚本（须 `git checkout` 恢复）
- 以为 CSS 变浅能改位图内容（须 `<picture>` + light PNG）
- Hot Restart 验 pubspec / wkwebview pin / 新 PNG

## 关联流水线文档

- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell启动与主题-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell启动优化与wkwebview兼容-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-stoioo-h5-shell-url-scheme-bridge-20260708]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
