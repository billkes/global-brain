# Teavoo · 编组 A 启动品牌 v2（游戏风 · 深浅主题）

> 日期：2026-07-14 · 工作区：`h5-shell-pipeline/output/Teavoo-Swift/Teavoo` · **20260714 归档**

## 目标

编组 A 第二版：AppIcon + Launch + H5 Splash **同 motif**，兼容 **Light / Dark**，贴合当前像素益智 **H5 游戏风**。

## 产出

| 资产 | 路径 | 尺寸 / 体积 |
|------|------|-------------|
| AppIcon v2 | `ios/Teavoo/Assets.xcassets/AppIcon.appiconset/AppIcon.png` | 1024×1024 · ~217KB |
| Launch v2 | `ios/Teavoo/Assets.xcassets/LaunchPlaceholder.imageset/launch_placeholder.png` | 1125×2436 · ~559KB（保尺寸） |
| 母版备份 | `design_assets/boot-v2/` | 同上 |
| LaunchBackground | `LaunchBackground.colorset` | light `#FFF7ED` / dark `#1E1B4B` |
| H5 Splash | `h5/src/views/SplashView.vue` | 透明底 + hero 卡 + ambient 同构 |

## 设计锚点

- **Motif**：pixel board 卡 + 橙/珊瑚/薄荷像素块 + 金星（与 Hub / Settings hero 一致）
- **Wordmark**：Teavoo · tagline `Pixel puzzles · color grades`
- **深浅**：Launch 深靛底 + 四角渐隐；浅色下 Native Veil α≈0.46 + `LAUNCH_L_BG` 融合
- **Native token**：`TeavooLaunchStyle` 已与 `global.css` `--bthfc-*` 对齐

## 规范更新

- [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]] 新增 **「H5 游戏风品牌资产 v2」** 专节

## 待验

- [ ] Simulator Dark / Light 冷启动：LaunchScreen → Veil → H5 Splash 无跳变
- [ ] 断网 Retry 两主题可读
- [ ] 编组 H：Launch 若需再压体积（禁缩像素）

## v3 修正（2026-07-14 午）

| 项 | 改动 |
|----|------|
| Launch 图 | `render_launch_v3.py` 原生 **1125×2436** 出图；hero 锚点屏高 **36%**；上下 **12% 渐隐** + 四角 vignette；~109KB |
| Veil | `WebViewController` `scaleAspectFill`（禁 `scaleToFill` 拉伸） |
| 模板 | `swift_shell` `WebViewController` 同步 `scaleAspectFill` |

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]]
- 加工索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Teavoo/h5-shell-pipeline-加工索引-20260714]]
- 规范：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
