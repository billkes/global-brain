# Hathoo · Logo/启动图生成 + 启动色统一

> 日期：2026-07-09  
> 产出：`output/Hathoo-OC/Hathoo/`  
> 批次：`task.csv` → Hathoo（已归档 · h5_oc_shell）

## 背景

用户要求：① 用技能生成 1024×1024 App Icon（<300KB）并替换；② 生成统一风格启动图；③ 启动时仍有纯蓝占位，需排查统一。

## Logo + 启动图

| 项 | 内容 |
|----|------|
| **技能链** | `design` logo brief · `ui-ux-pro-max` color/style 检索 · AI 生成双色系几何瑜伽图标 |
| **品牌色** | 蓝 `#2563EB` · 紫 `#7C3AED` · 粉 `#EC4899` · 画布 `#FAF5FF` |
| **App Icon** | `Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png` · 1024×1024 · **102KB**（pngquant） |
| **启动图** | `launch_placeholder.imageset/launch_placeholder.png` + `assets/hahv_launch/launch_placeholder.png` · 1125×2436 · 188KB |
| **布局** | 淡紫氛围底 + 居中圆角 icon + 「Hathoo」+ 「Neat & Hold」 |
| **LaunchScreen** | `Base.lproj/LaunchScreen.storyboard` 背景 `#FAF5FF` |

## 启动纯蓝根因与修复

启动链路四层须同色，缺一即闪蓝：

```
LaunchScreen → UIWindow → LaunchVeil → H5 /splash
```

| 层 | 根因 | 修复 |
|----|------|------|
| **UIWindow** | `HahvAppDelegate` `window.backgroundColor` 仍为 `#2563EB` | 改为 `#FAF5FF` |
| **LaunchVeil HUD** | 深色 HUD + 蓝 spinner 叠在浅色启动图上 | 浅色玻璃卡片 + 紫 spinner `#7C3AED` |
| **H5 /splash** | `.c-hahv-splash` 全屏蓝紫渐变；ambient 在 splash 场景被隐藏 | 透明底 + 启用 splash ambient；mark 卡片布局对齐原生启动图 |
| **LaunchScreen** | storyboard 背景曾改但仍可能被旧构建缓存 | 背景 `#FAF5FF` + xcassets 新图 |

### 改动文件

- `Hathoo/HahvAppDelegate.m`
- `Hathoo/HahvHostController.m`（veil HUD 浅色化）
- `h5_site/hahv_entry.htm`（splash CSS + `renderSplash` + `data-hahv-scene="splash"` ambient）

## 验收

| 检查项 | 动作 |
|--------|------|
| OC 资产 | Xcode **Stop → 全量 Run**（禁 Hot Restart） |
| H5 dev | `h5EntryUrl` 指向完整 entry；静态服务重启后冷启动 |
| 链路 | LaunchScreen → Veil → H5 splash 均为 `#FAF5FF` 氛围，无纯蓝帧 |

## 关联会话（同日前序）

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-demo-mock灌数-20260709]] — mock clear/import
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-H5精修与功能修复-20260709]] — Store/ambient/Neat & Hold 收敛

## 未改

- 远程 prod H5 部署（须人工同步 `h5_site/` 后线上 splash 才一致）
- canonical `scripts/demo_mock/import_demo.py`（Hathoo 包内 h5 扩展版）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
