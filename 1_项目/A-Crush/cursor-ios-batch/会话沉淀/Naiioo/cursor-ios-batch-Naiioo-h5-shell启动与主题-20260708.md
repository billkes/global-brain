# Naiioo：h5_shell 灰屏启动修复与系统主题 / Welcome 浅色 Hero（20260708）

> 包路径：`output/Naiioo-H5/Naiioo/` · `h5_shell` · Terminal dark + 法国人 persona。

## 现象

1. 冷启动后长期灰屏或直接进入 Retry（Unable to load content），无法到 Welcome。
2. 修复后可进 Welcome，但系统为浅色模式时整 App 仍显深色；Welcome 顶图 `zsnar_welcome_hero.png` 为深色烘焙图，与下方浅色卡片不协调。

## 根因链

| 序号 | 层 | 根因 |
|------|-----|------|
| 1 | **Asset** | `pubspec.yaml` 仅声明 `assets/zsnar_vault/`，Flutter **不递归子目录** → `zsnar_panels/` 内 JS/PNG 未进 bundle |
| 2 | H5 | `zsnar_legal_bundled.js` / `zsnar_core.js` 404 → `hasRouter:false` → `loadzsFailed` |
| 3 | Flutter | 曾用 `rootBundle` 注入 JS 兜底，同样因 asset 缺失失败 |
| 4 | 主题 | `main.dart` 硬编码 `Brightness.dark`；H5 `:root` 仅 Terminal Dark token |
| 5 | 素材 | Welcome hero 仅一张深色 PNG；CSS 无法把位图内容变浅 |

终端关键报错：

```
Unable to load asset: "assets/zsnar_vault/zsnar_panels/zsnar_legal_bundled.js"
H5 diag: {"hasRouter":false,"htmlLen":0,"booted":false}
```

## 修复摘要

### 启动链路

- `pubspec.yaml` 增加 `assets/zsnar_vault/zsnar_panels/`
- `zsnar_entry.htm` 恢复 `<script src>` 加载 legal + core；head 内联 `ZsnarBridge`
- `zsnar_vault_dock_anchor.dart`：WebView 先挂载；仅 main frame 错误触发 Retry；移除 rootBundle 注入；`onPageFinished` dispatch 兜底；Launch Veil 1200ms fallback
- `ZsnarFlutterViewController.swift`：`viewDidAppear` / `viewDidLayoutSubviews` 强制清除原生 LaunchScreen

### 系统主题

- `main.dart`：`ThemeMode.system` + light/dark `ThemeData`
- `zsnar_baseline.css`：`:root` 浅色 token；`@media (prefers-color-scheme: dark)` Terminal Dark；Welcome/Splash 渐变与 legal scrim 用 CSS 变量
- `ZsnarLaunchzsVeil`：浅色 `#F6F8FA` / 深色 `#0D1117`

### Welcome 浅色 Hero

- 新增 `zsnar_welcome_hero_light.png`（750×480，奶油色 flat-lay，与深色版同构图）
- `zsnar_core.js`：`<picture>` — light 默认 light PNG，dark 用原 hero
- 登记 `image_prompts.json`、`本包视觉锁.json`

### 其它

- `zsnar_nova_unit_anchor.dart`：`getDeviceInfo.safeArea` 取 `max(padding, viewPadding)`（WKWebView env safe-area 常为 0）
- Welcome / Legal **Salon Ledger Consent Pass** 差异化（`zsnar_core.js` + `zsnar_render.js` + baseline CSS）

## 验收

- `flutter clean && flutter run`：Splash → Welcome → 主流程；无 Retry
- 系统浅色：Welcome 白底 + 浅色 hero；系统深色：Terminal Dark + 原 hero
- AssetManifest 含 `zsnar_panels/*` 全部 7 个文件（含 `zsnar_welcome_hero_light.png`）

## 反模式（本包教训）

- 只声明 vault 根目录、不写 `zsnar_panels/` 子路径
- 用 Hot Restart 验收 pubspec asset 变更（须 full rebuild）
- 以为改 CSS token 就能让深色 PNG 变浅色（须 `<picture>` 或换素材）
- `ThemeData(brightness: dark)` 写死导致 Retry / Launch Veil 与系统浅色不一致

## 关联流水线文档

- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-index-grid-hub-导航与assets热更-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-vault-panels-pubspec-非递归-pitfalls-20260708]]（本次新增）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
