# Prepoo · Git 初始化 · Save 修复 · 启动图铺满 · Plaza 音频

> 日期：2026-07-10  
> 产出：`/Users/ios-dev/Desktop/Prepoo/`（h5_swift_shell 本地）  
> 远程：`https://codeup.aliyun.com/6366640f0cd435624679b545/linlin/Prepoo-Swift.git`  
> 批次：`task.csv` → Prepoo（活跃）

## 背景

接续 Logo/启动图生成会话，本轮完成：Codeup 仓库初始化、Add Item 保存无效修复、原生启动图四边留白、Bridge Plaza 入口恢复与音频验权补齐。

## 1. Git 仓库初始化

| 项 | 内容 |
|----|------|
| 远程 | `Prepoo-Swift.git`（Codeup） |
| 分支 | `main` · 初始提交 `6e27957`（117 文件） |
| 忽略 | 根 `.gitignore` + `h5/.gitignore` + `ios/.gitignore` |
| 忽略要点 | `node_modules` · `dist` · `xcuserdata` · `DerivedData` · `Pods` · `.env` · 签名文件 |

## 2. Add Item Save 无效

| 项 | 说明 |
|----|------|
| **现象** | Hub「+ Item」进入 Add Item，填表后 Save 无反应 |
| **根因** | `save()` 在 `!listId` 时静默 `return`；Hub 链 `/app/lists/item/add` 未带 `?listId=` |
| **修复** | `resolveDefaultList(childId)` 自动选首清单或建 `Supply List`；校验失败显示 `setup-error`；`useActiveChild` 修正失效 `activeChildId`；静态路由 `lists/item/add` 提前于 `lists/:id` |

**改动**：`AddItemView.vue` · `storage.ts` · `useActiveChild.ts` · `router/index.ts`

## 3. 启动图未铺满屏幕

| 项 | 说明 |
|----|------|
| **现象** | 冷启动启动图四周露 `LaunchBackground` 浅蓝边（letterbox） |
| **根因** | `Info.plist` `UILaunchScreen` 的 `UIImageName` 系统按居中等比缩放，非铺满 |
| **修复** | 系统层仅 `UIColorName` 全屏底色；LaunchVeil `scaleToFill`；四层同色 `#CEEDFD`（206,237,253）；启动图升 `1290×2796` |

**改动**：`Info.plist` · `PrepooApp.swift` · `WebViewController.swift` · `LaunchBackground.colorset` · `launch_placeholder.png`

## 4. Bridge Plaza 入口 + 音频

### 4.1 入口恢复

| 项 | 内容 |
|----|------|
| 路由 | `#/plaza` → `PlazaView.vue` |
| 入口 | Settings → Colophon → **Desk bridge tools** |
| 备用 | 版本号长按 2s 或连点 5 次 |
| 样式 | 恢复 `global.css` `.plaza-*` |

### 4.2 音频验权（Plaza 专用）

v1 业务页仍不用麦克风；仅 Plaza 测 Bridge。

| 层 | 交付 |
|----|------|
| iOS | `AudioRecorderManager.swift` · `startRecording`/`stopRecording` · `NSMicrophoneUsageDescription` |
| H5 | `bridge.ts` 录音 API + Web fallback · `PermissionType` 含 `microphone` |
| Plaza | Audio 区 Start/Stop Record + 预览播放器；Permissions 区 Mic Status/Request |

## 音频使用全景（会话内审计）

| 位置 | 状态 |
|------|------|
| H5 业务 views | 无录音（v1 语音备注若另有会话则不在本篇） |
| Plaza | ✅ 验权 |
| `PermissionManager.swift` | `microphone` 桩（现已被 Plaza 调用） |
| `WebBridgeHandler` | ✅ `startRecording`/`stopRecording` |
| `Info.plist` | ✅ `NSMicrophoneUsageDescription` |

## 验收

| 检查 | 动作 |
|------|------|
| Save Item | Hub → + Item → Save → 进清单详情 |
| 启动图 | Xcode Stop → 全量 Run 冷启动，无四边留白 |
| Plaza | Settings → Desk bridge tools → Audio Start/Stop（真机） |
| Git | `git push -u origin main`（需 Codeup 登录） |

## 关联会话（同日）

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-logo启动图生成-20260710]] — Logo v2 + 首版启动图
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-h5-swift-glass-plaza-iap-20260710]] — Glass · IAP · 311400

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
