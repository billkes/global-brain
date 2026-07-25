# Rolioo · H5 加工全链修复与深色对比度

> 2026-07-15 · 活跃包 · `h5_swift_shell` · `output/Rolioo-Swift/Rolioo` · batch TEST-0714

## 会话概要

Rolioo-Swift 真机/H5 联调阶段，集中修复 Export Save 挂起、Tab 滚动、Bridge Plaza 超时、Export 按钮不可见、Run detail 拥挤、部署 URL 同步、全局 Ambient 背景，以及深色模式对比度不足。

## 1. Export Save 一直 Saving

### 现象

Export 页点击 Save 后长时间停在 Saving，无回调。

### 根因

- 1080 PNG base64 经 WKWebView Bridge 体积过大
- `document.fonts.load` 可能挂起
- 预览 canvas 直传 base64 路径不稳定

### 修复

| 层 | 改动 |
|----|------|
| H5 | 预览 canvas → JPEG 压缩 → `writeFile` → `saveImage({ path })` |
| H5 | `bridgeCallWithTimeout` 全链路超时 |
| H5 | `ensureFonts` 2s 超时 |
| Swift | `saveImage` 支持 `path` 参数读本地文件 |

**文件**：`ExportView.vue`、`exportScoreCard.ts`、`bridge/index.ts`、`nryp_web_bridge_handler_or.swift`

## 2. Tab 三页无法滚动

### 根因

`.tab-layout > :first-child { overflow: hidden }` 覆盖了 `.hub-page/.compare-page/.settings-page` 的 `overflow-y: auto`。

### 修复

- 去掉 `first-child` 的 `overflow: hidden`
- 补 `-webkit-overflow-scrolling: touch`

**文件**：`preview-tabs.css`

## 3. Bridge Plaza 点击一直 Running

### 根因

- Test purchase SKU `311400` 无效（应为 `Dice00`–`Dice18`）
- 缺 `getDeviceInfo` / `copyToClipboard` Bridge 实现
- IAP 调用无超时

### 修复

- SKU 改 `Dice00`
- Plaza 全链路 `bridgeCallWithTimeout`
- Swift IAP 校验 + 超时；App 启动初始化 IAP
- 补 Bridge 实现

**文件**：`PlazaView.logic.ts`、`purchaseFlow.ts`、`kie_iap_manager_lc.swift`、`nryp_web_bridge_handler_or.swift`、`fjnd_app_entry_mv.swift`

## 4. Export 预览美化 + Save 按钮不可见

### 根因

Export 页未继承 `--cta`，`.cta-game` 渐变失效；Save 按钮依赖失效样式。

### 修复

- sticky 自包含 `.export-save-btn`
- Canvas 双列 score card 排版
- `.export-page` 加入 token 作用域

**文件**：`ExportView.vue`、`exportScoreCard.ts`、`preview-tabs.css`

## 5. Run detail 日志列表左右太挤

### 修复

卡片头/列表容器/条目 padding 增至 12–14px；tag chip 允许换行。

**文件**：`run-detail-game.css`、`preview-tabs.css`

## 6. 部署 URL + H5 打包

| 环境 | URL |
|------|-----|
| Dev | `http://192.168.11.74:5174/`（`h5-post --sync-dev-url`） |
| Prod | `https://test.darin.beauty/rolioo/` |

- Swift 入口：`mnwg_shell_config_qg.swift` → `dwxh5EntryUrlJg`
- 构建：`cd h5 && npm run build:deploy`

## 7. 全局背景 + Ambient 动画

### 实现

- 新增 `src/styles/ambient.css`
- `App.vue` 多层：base、aurora、mesh、orb、grid、spark、ray、vignette
- Tab/子页背景改 `transparent`
- `global.css` body 底色 + ambient token override
- 用户反馈不明显后二次加强光晕

**文件**：`ambient.css`、`App.vue`、`main.ts`、`global.css`

## 8. 深色模式对比度

### 现象（Home 深色模式截图）

1. Dock 非激活 Tab（Compare / More）：浅灰字在奶油 pill 上几乎不可见
2. Stat 卡片标签（BOARDS PLAYED 等）可读性不足
3. Board 图例小字低对比
4. Hero 副标题在深色渐变上偏淡

### 修复

| 区域 | 改动 |
|------|------|
| Dock | `--dnmrl-tab-inactive: #44403C`（白 pill 上 ~9.5:1） |
| 分区标签 | `--dnmrl-section-label: #D6D3D1` |
| 浅色浮层 | turn-strip / cta-hint 用 `--on-light-fg/muted`；stat 标签 `#E7E5E4` |
| Hero 副标题 | opacity 0.96 + text-shadow |
| 棋盘图例 | `game-board.css` 标题/进度/图例用 `--on-light-fg/muted` |

**文件**：`global.css`（post-THEME 对比度补丁）、`preview-tabs.css`、`game-board.css`

### 验证

```bash
cd output/Rolioo-Swift/Rolioo/h5 && npm run build:deploy
# iOS 深色模式：Home / Compare / More / Run detail
```

## 关键路径

| 用途 | 路径 |
|------|------|
| H5 源码 | `output/Rolioo-Swift/Rolioo/h5/` |
| 部署产物 | `h5_site/rolioo/index.html` |
| Tab/Hub 样式 | `h5/src/styles/preview-tabs.css` |
| 棋盘样式 | `h5/src/styles/game-board.css` |
| 主题 token | `h5/src/styles/global.css` |
| Ambient | `h5/src/styles/ambient.css`、`App.vue` |
| Bridge | `ios/.../nryp_web_bridge_handler_or.swift` |
| IAP | `ios/.../kie_iap_manager_lc.swift` |
| H5 入口 URL | `ios/.../mnwg_shell_config_qg.swift` |

## 未提纯

单包 Rolioo 会话，Export Save / WKWebView Bridge 体积等已有前序 pitfalls；深色对比度为 design token 层 patch，暂不满足 ≥2 项目共性门槛。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Rolioo]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
