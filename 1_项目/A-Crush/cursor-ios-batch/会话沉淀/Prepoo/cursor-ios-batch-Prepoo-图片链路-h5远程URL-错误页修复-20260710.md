# Prepoo · 图片链路 prepoo-asset · 远程 H5 URL · 错误页修复

> 日期：2026-07-10  
> 产出：`/Users/ios-dev/Desktop/Prepoo-Swift/`（h5_swift_shell · 活跃批次 `task.csv` → Prepoo）  
> 关联会话 transcript：`0837d77e-10b7-4a89-b55b-7fc7fd38c6cb`

## 背景

用户要求按流水线规范完成三件事：

1. **图片链路合规**：H5/iOS 持久化与展示禁止 base64，改用相对路径 + 自定义 scheme。
2. **H5 部署 URL**：壳层硬编码 `https://test.darin.beauty/{appSlug}/{h5SiteEntry}`，禁止 plist / `#if DEBUG` 分支。
3. **错误页视觉修复**：此前错误态复用全屏 `LaunchPlaceholder` 导致「Unable to Connect」与背景「Prepoo」大字叠压。

## 图片管线（base64 → 相对路径 + prepoo-asset://）

### 约定

| 项 | 值 |
|----|-----|
| 存储路径 | `photos/seed/*.jpg`、`photos/item_*.jpg`（Documents） |
| 展示 URL | `prepoo-asset://local/{path}` |
| 种子图来源 | iOS `SeedBundle/*.jpg` 首次启动复制到 Documents |
| H5 dev 残留 | `dist/photos/seed` 仅浏览器开发用，真机走 SeedBundle |

### iOS 新增/改动

| 文件 | 职责 |
|------|------|
| `PrepooShellConfig.swift` | `assetScheme`、`h5EntryUrl` 常量 |
| `PrepooFileVault.swift` | 按 path 组件拼接；bundle / Documents 解析 |
| `PrepooAssetScheme.swift` | `WKURLSchemeHandler` 服务 `prepoo-asset://local/` |
| `PrepooSeedAssets.swift` | 种子 JPG 复制到 Documents |
| `ImagePickerCoordinator.swift` | 选图返回 `{ path }` 写入 `photos/item_*.jpg` |
| `WebBridgeHandler.swift` | `mediaServe`、`ensureSeedAssets` |
| `WebViewController.swift` | 注册 scheme handler |
| `SeedBundle/*.jpg` | 5 张演示种子图 |

### H5 改动

| 文件 | 职责 |
|------|------|
| `seedPaths.ts` | 种子相对路径常量 |
| `media.ts` | `mediaUrl()` / `pickImagePath()` |
| `mockDemo.ts` | 演示数据用路径常量 |
| `storage.ts` | `ensureSeedAssets`、legacy base64 迁移 |
| `bridge.ts` | 桥接 ensureSeed / mediaServe |
| 删除 `image.ts` | 移除 base64 工具 |
| 组件/页面 | `PhotoAttach` 等改用 `mediaUrl` |

### 根因（Backpack 破图）

`appendingPathComponent` 把整段 `photos/seed/x.jpg` 当单段目录名 → 解析失败；改为按 `/` 拆组件拼接 + bundle 多路径 fallback。

## 远程 H5 URL 硬编码

| 项 | 值 |
|----|-----|
| `h5EntryUrl` | `https://test.darin.beauty/prepoo/erbpv_entry.htm` |
| 解析 | `WebContentResolver.resolve()` 恒 `.remote(url)` |
| 已移除 | `Info.plist` 的 `PrepooWebURL` / `PrepooWebURLDebug` / `PrepooUseBundledH5` |
| 登记 | `本包登记信息.json` 补 `appSlug` / `h5SiteEntry` |

### HTTP 错误态

- `decidePolicyFor navigationResponse`：主框架 HTTP ≥ 400 → cancel
- `WebShellViewModel.handleHttpError()`：404/5xx 文案
- `showLoadErrorState(title:message:)` 展示错误 overlay
- `didFinish` 在错误 overlay 可见时不撤 Veil

**404 根因**：H5 尚未部署到上述 URL；壳正确拦截并展示错误页。

## LaunchBackground 对齐

- `LaunchBackground.colorset` → `#CEEAFD`（与 `LaunchPlaceholder` 顶部一致）
- `PrepooLaunchStyle.backgroundColor` 同步

## 错误页 UI 修复（本次收尾）

### 问题

`setupErrorOverlay()` 使用全屏 `LaunchPlaceholder` + 半透明白 scrim，标题直接叠在背景「Prepoo」品牌字上，可读性差。

### 修复

| 层 | 实现 |
|----|------|
| 背景 | 新增 `PrepooShellBackdropView`：H5 `DeskBg` 同款渐变 `#e0f2fe → #f0f9ff → #ffffff` + 三色柔光 orb |
| 内容 | 居中白卡片（圆角 24、轻阴影），内含 SF Symbol `wifi.exclamationmark`、标题、说明、Retry |
| 禁止 | 错误态**不再**使用 `LaunchPlaceholder` 作背景 |

改动文件：`PrepooApp.swift`、`WebViewController.swift`（`setupErrorOverlay`）。

## 构建与部署

```bash
cd Prepoo/h5 && npm run build:deploy
# 上传 dist/erbpv_entry.htm → test.darin.beauty/prepoo/
```

## 流水线铁则（本包）

- 图片：路径 + `prepoo-asset://`，禁 base64 持久化
- Shell：单条硬编码 `h5EntryUrl`，无模拟器/debug URL 分支
- LaunchScreen：`LaunchBackground` 纯色；品牌图仅 LaunchVeil / LaunchPlaceholder

## 未做 / 可选

- `sync:seed` 仍可能写 `public/photos/seed`（浏览器 dev 残留，可后续收敛为仅 `ios/SeedBundle`）
- H5 未部署时仍需手动 `build:deploy` + 上传

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
