# Prepoo · iOS Logo/启动图 Agent 生成 + shellReady 启动时序

> 日期：2026-07-10  
> 产出：`/Users/ios-dev/Desktop/Prepoo/`（h5 **Swift** 壳 · 非 `output/` Flutter 批次）  
> 批次：`task.csv` → Prepoo（活跃）

## 背景

`/hukess-start`：为 Prepoo iOS 生成与 H5 统一的 Logo/启动图，并根治启动屏加载闪帧。用户后续明确要求：**用 AI 生成图片资产（禁 Python 绘图）**；Logo 换创意；启动图须 **1125×2436** 且体积合规。

## 品牌锚点（Cool Desk Utility）

| Token | 值 |
|-------|-----|
| 主色 | `#0F766E` 深青绿 |
| 强调 | `#F59E0B` 琥珀 |
| 辅色 | `#1D4ED8` 靛蓝 |
| 背景 | `#DCEEF5` / `#EEF2F6` 冷灰蓝纸面 |
| Slogan | *School prep, under control — on your device.* |

## 资产交付（定稿）

| 资产 | 设计 | 路径 | 规格 · 体积 |
|------|------|------|-------------|
| **App Icon** | 深青绿底 + 白色剪贴板清单 + 琥珀勾选（**非**渐变 P 字母） | `AppIcon.appiconset/AppIcon.png` | 1024×1024 · **207KB** · RGB 无 alpha |
| **启动图** | 冷蓝渐变 + 玻璃卡片 + 剪贴板 mark + Prepoo 文案 + 底进度条 | `LaunchPlaceholder.imageset/launch_placeholder.png` | **1125×2436** · **229KB** · RGB |

### 生成与后处理

| 步骤 | 说明 |
|------|------|
| 生成 | Cursor Agent `GenerateImage` · Icon `1:1` · 启动图 `9:16` |
| 尺寸修正 | AI 启动图实际 **1024×1536** → PIL `cover crop` 至 **1125×2436**（禁拉伸变形） |
| 压缩 | `pngquant --quality=65-82`（对齐 Hathoo：<300KB Icon · ~200KB Launch） |
| Catalog | `LaunchPlaceholder.imageset/Contents.json` 写明 `width:1125` `height:2436` |
| 清理 | 删除 `ios/scripts/generate_brand_assets.py`（用户禁 Python 绘图） |

## 启动时序修复（h5_swift_shell）

根因：`onPageFinished` 过早撤 loading overlay，WebView 尚未绘制 H5 `/splash` → 双闪/换图感。

```
LaunchScreen（LaunchPlaceholder 1125×2436）
  → LaunchVeil（同图 scaleAspectFill）
  → WebView 透明 loadRequest
  → H5 Splash 双 rAF → prepBridge shellReady
  → 撤 Veil，露出已绘制 WebView
```

| 层 | 修复 |
|----|------|
| **LaunchScreen** | `Info.plist` `UIImageName` = `LaunchPlaceholder` + `LaunchBackground` `#DCEEF5` |
| **Window / VC** | `PrepooLaunchStyle.backgroundColor` `#DCEEF5` |
| **LaunchVeil** | `UIImageView(LaunchPlaceholder)` 替换原 ✦+进度条 HUD |
| **Bridge** | `WebBridgeHandler` 处理 `shellReady` → `handleShellReady()` |
| **H5** | `SplashView` 双 `requestAnimationFrame` 后 `notifyShellReady()` |
| **兜底** | `didFinish` 后 4s 无 `shellReady` 仍撤 Veil |

### 改动文件

- `ios/Prepoo/WebViewController.swift`
- `ios/Prepoo/Bridge/WebBridgeHandler.swift`
- `ios/Prepoo/PrepooApp.swift`
- `ios/Prepoo/Info.plist`
- `ios/Prepoo/Assets.xcassets/*`
- `h5/src/services/bridge.ts`
- `h5/src/views/SplashView.vue`

## 验收

| 检查项 | 动作 |
|--------|------|
| 资产尺寸 | `sips -g pixelWidth -g pixelHeight` → Icon 1024² · Launch **1125×2436** |
| 冷启动 | Simulator **删 App → 全量 Run**（禁 Hot Restart） |
| 链路 | LaunchScreen → Veil → H5 Splash 无黑闪/换图 |
| DEBUG H5 | `PrepooWebURLDebug` → `http://127.0.0.1:5174` + `npm run dev` |

## 未改

- H5 `/splash` CSS 仍为渐变 **P** 字 mark，与原生剪贴板 icon **未强制同构**（用户未要求同步）
- 远程 prod H5 部署（`PrepooWebURL`）须人工 build 上传后线上 `shellReady` 才生效

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-logo启动图与启动色统一-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-logo启动图生成-20260710]] — 同日前序（书包 Logo v2 迭代，与本会话剪贴板定稿不同轮）
