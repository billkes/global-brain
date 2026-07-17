# Peopio — Agent 生图与 Native 配图接入（2026-07-17）

> 包：`output/Peopio-Swift/Peopio` · batch TEST-0717 · `h5_swift_shell`  
> 触发：用户要求对 Peopio 做与 Yeario 同类的 logo/启动图/双主题壁纸/Seed 配图，且 **必须使用 Agent 生图**（非 Pillow 脚本）。  
> 前序：[[_cross/h5-shell-pipeline-Yeario-Peopio-编组AHB-20260717]]（编组 A/H 占位→真图首轮）· Yeario 同会话曾用脚本绘制，用户随后明确要求 Agent 路径。

## 会话脉络

| 阶段 | 内容 |
|------|------|
| 1 | 读第二大脑易错点：Launch Native 单份、尺寸锁定、壁纸 Native 分发、Seed 编组 I |
| 2 | Cursor `GenerateImage` 出 9 张母版（AppIcon / Launch / 壁纸×2 / export / retry / seed×3） |
| 3 | `sips` 锁像素 → pngquant / JPEG 保尺寸压图 → 落盘 Canonical |
| 4 | H5 `ambientWallpaper` + Seed bootstrap + People 头像展示 + Swift 工程/xcodegen |

## 生图来源

**Cursor GenerateImage Agent**（非 `render_*.py` Pillow、非 design skill Gemini CLI）。

母版暂存：`.cursor/projects/.../assets/peopio-*-agent.png`  
工程真源：`design_assets/boot-brand/` → cp 至下方 Canonical。

## 已生成资源（尺寸已 `sips` 验证）

| 资源 | 路径 | 尺寸 | 体积 |
|------|------|------|------|
| AppIcon | `Assets.xcassets/AppIcon.appiconset/AppIcon.png` | 1024×1024 | ~5KB |
| Launch | `LaunchPlaceholder.imageset/launch_placeholder.png` | 1125×2436 @3x | ~290KB |
| 浅色壁纸 | `assets/bundled_vault_zq_xr/peopio-stage-wallpaper-light.jpg` | 1125×2436 | ~86KB |
| 深色壁纸 | `…/peopio-stage-wallpaper-dark.jpg` | 1125×2436 | ~114KB |
| Export 框 | `beydd_export_rhythm_frame.png` | 1080×1920 | ~232KB |
| Retry | `beydd_panel_retry_offline.png` | 320×240 | ~12KB |
| Seed Alex | `af_seed_bundle_ja/seed_avatar_alex_01.jpg` | 600×800 | ~95KB |
| Seed Maria | `af_seed_bundle_ja/seed_avatar_maria_01.jpg` | 600×800 | ~163KB |
| Seed Slide | `af_seed_bundle_ja/seed_slide_01.jpg` | 800×600 | ~94KB |

视觉：学院藏青 `#1E3A5F` + 金 `#A16207` + 纸色 `#F8FAFC`；AppIcon 为 gold **P** + wizard lane bars；Seed 为静物（无真人脸）。

## 工程接入

| 层 | 变更 |
|----|------|
| iOS | `project.yml` 增 `assets/bundled_vault_zq_xr`；`UILaunchScreen` + `UIImageName: LaunchPlaceholder`；LaunchVeil `scaleAspectFit`；retry 读 `beydd_panel_retry_offline.png` |
| Swift | `XoozSeedAssetsMa` 注册 3 seed；`PanfBundleMediaJw` 搜 `bundled_vault_zq_xr` |
| H5 | 新建 `ambientWallpaper.ts`；`App.vue` / `SplashView.vue` 壁纸层；`defaultSeed.ts` avatarPath + slidePaths；People 列表/速览头像 |
| Dev | `vite.config.ts` `/wallpaper`、`/assets/img` 直读 `ios/Peopio` |
| 登记 | `本包资源布局.json` · `image_prompts.json/md` 共 9 slot |

## 易错点对齐

- Launch **仅 Native 单份**；`test ! -f h5/assets/*/launch_placeholder.png` ✅
- 壁纸 **JPEG <300KB** 随 Native 包；H5 Bridge blob，禁 CSS custom scheme 背景
- 压图 **不缩放像素**；AppIcon 须从 Agent 母版恢复，勿被错误 pngquant 批次覆盖
- 真机看壁纸/Seed：**重装含新资源的 iOS 包**；清数据后首跑可见 demo 档案配图

## 验证

```bash
cd output/Peopio-Swift/Peopio
xcodegen generate
sips -g pixelWidth -g pixelHeight ios/Peopio/Assets.xcassets/LaunchPlaceholder.imageset/launch_placeholder.png
test ! -f h5/assets/beydd_launch/launch_placeholder.png
```

## 未做

- 未 git commit（用户未要求）

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 对照包：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]]
- 编组 A/H 前序：[[_cross/h5-shell-pipeline-Yeario-Peopio-编组AHB-20260717]]
- 易错：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]]
- Launch 单份：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Launch-Native单份真源-20260713]]
