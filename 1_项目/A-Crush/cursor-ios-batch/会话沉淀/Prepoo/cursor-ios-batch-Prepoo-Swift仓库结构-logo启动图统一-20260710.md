# Prepoo-Swift · 仓库结构修正 + Logo/启动图统一 + 1125×2436

> 日期：2026-07-10  
> 产出：`/Users/ios-dev/Desktop/Prepoo-Swift/`（h5_swift_shell · 非 `output/` Flutter 批次）  
> 批次：`task.csv` → Prepoo（活跃 · tool_flutter 登记；本仓为 Swift 壳平行实现）

## 背景

1. **仓库根目录配错**：`.git` 落在 `Prepoo-Swift/Prepoo/`，应对齐 Quiloo-Swift / Hathoo-OC（根在 `*-Swift/` 或 `*-OC/`，代码在子目录 `Prepoo/`）。
2. **Logo/启动链路不统一**：需创意新 Logo，并统一 App Icon · 原生 Launch Veil · H5 Splash。
3. **启动图规格**：用户明确要求 **1125×2436**（iPhone @3x 竖屏标准）。

## 仓库结构修正

### 目标结构

```
Prepoo-Swift/
├── .git
├── .gitignore
├── .cursorignore
└── Prepoo/
    ├── h5/
    ├── ios/
    └── …
```

### 操作

| 步骤 | 说明 |
|------|------|
| 上移 `.git` | `Prepoo/ → Prepoo-Swift/` |
| 索引前缀 | 全部 tracked 路径加 `Prepoo/` |
| `.gitignore` | 上移至根；`h5/` 规则改为 `Prepoo/h5/…` |
| `.cursorignore` | 新增，隔离 `../*-Swift/`、`../*-OC/` |
| 远程 | `Prepoo-Swift.git` 不变 |

### Git 提交（`/hukess-commit` · 5 次中文 commit + push）

| Commit | 说明 |
|--------|------|
| `031619b` | chore: 调整仓库根目录至 Prepoo-Swift |
| `9259956` | docs: 更新产品文档与主题代码布局 |
| `4992e6a` | feat(h5): Calm Desk 设计系统与业务页重构 |
| `e2b46ef` | feat(ios): WebView 壳层与 Bridge 扩展 |
| `612bcad` | chore: iOS 构建脚本 |

## Logo 创意：「叠卡清单」

三层白色圆角卡片叠放 → 清单 / 预算 / 到期三条主线；顶层 teal 对勾 + 暖橙 `#fb923c` 倒计时圆点；背景 teal `#14b8a6` → sky `#0ea5e9` 渐变。

| 触点 | 路径 | 规格 |
|------|------|------|
| App Icon | `Prepoo/ios/Prepoo/Assets.xcassets/AppIcon.appiconset/AppIcon.png` | 1024×1024 |
| 启动图（Launch Veil） | `LaunchPlaceholder.imageset/launch_placeholder.png` | **1125×2436** @3x |
| H5 Logo mark | `Prepoo/h5/src/assets/prepoo-logo-mark.png`（`PrepooLogo.vue` import 内联进单文件包） | 同 App Icon |
| apple-touch-icon | `Prepoo/h5/public/apple-touch-icon.png` | 1024×1024 |

生成方式：Cursor `GenerateImage`（Icon `1:1` · Splash `3:4`）→ PIL cover crop 至 **1125×2436**（禁拉伸变形）。

## 启动链路对齐

```
UILaunchScreen（LaunchBackground #e0f2fe）
  → LaunchVeil（LaunchPlaceholder 1125×2436 scaleToFill）
  → H5 SplashView（同 PNG mark + Prepoo 字标，去掉 glass-card 减少换图感）
  → shellReady 撤 Veil
```

| 层 | 改动 |
|----|------|
| `LaunchBackground.colorset` | `#e0f2fe`（与启动图顶色一致） |
| `PrepooLaunchStyle.backgroundColor` | 同步 `#e0f2fe` |
| `SplashView.vue` | 布局贴近原生启动图；底纹 checklist pattern |
| `PrepooLogo.vue` | SVG → 统一 PNG mark（Vite 单文件内联） |
| `LaunchPlaceholder Contents.json` | `scale: 3x` + filename |
| `npm run build:ios` | 更新 `Prepoo.html` 单文件包 |

## 验收

| 检查项 | 命令 / 动作 |
|--------|-------------|
| 启动图尺寸 | `sips -g pixelWidth -g pixelHeight launch_placeholder.png` → **1125 2436** |
| Icon 尺寸 | 1024×1024 |
| 冷启动 | Simulator 删 App → 全量 Run |
| 视觉 | Launch Veil → H5 Splash logo 同构、无突兀换标 |

## 未提交

Logo/启动图/1125 规格修正与 `Prepoo.html` rebuild 在用户 `/hukess-end` 时尚未 git commit（工作区有改动）。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- 相关：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-iOS-logo启动图-shellReady-20260710]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-logo启动图生成-20260710]]
