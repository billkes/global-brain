# h5-shell-pipeline — Yeario Agent 壳配图 · 双主题壁纸 · Seed（2026-07-17）

> 包：`output/Yeario-Swift/Yeario` · batch TEST-0717 · `h5_swift_shell` · 元音桥接 `zpwcq`

## 背景

用户要求生成 Logo、启动图、双主题背景图、Seed 模拟配图，并强调尺寸与第二大脑易错点。首轮用 Pillow 程序化脚本出图；用户明确要求 **Agent 生图** 后，改用 Cursor `GenerateImage` + 落盘脚本重做全部 raster。

## 一、资源清单（Canonical · 尺寸锁定）

| 资源 | 路径 | 尺寸 | 来源 |
|------|------|------|------|
| AppIcon | `ios/Yeario/Assets.xcassets/AppIcon.appiconset/AppIcon.png` | 1024×1024 | Agent |
| Launch | `LaunchPlaceholder.imageset/launch_placeholder.png` | 1125×2436 @3x | Agent |
| 浅色壁纸 | `assets/media_ae_raster_fu/yeario-stage-wallpaper-light.png` | 1125×2436 | Agent |
| 深色壁纸 | `assets/media_ae_raster_fu/yeario-stage-wallpaper-dark.png` | 1125×2436 | Agent |
| Export 框 | `zpwcq_export_yearbook_frame.png` | 1080×1920 | Agent |
| Retry | `zpwcq_panel_retry_offline.png` | 320×240 | Agent |
| Seed ×3 | `ye_seed_bundle_uv/seed_{bedside,desk,window}_01.jpg` | 600×800 | Agent |

**视觉锁**：青 `#0D9488` · 薄荷 `#F0FDFA` · 橙 `#EA580C` · Reminder Ring 同心轨道 motif。

## 二、生图与落盘流程

### Agent 母版（Cursor GenerateImage）

9 张母版写入 Cursor assets 后归档至 `design_assets/boot-brand/agent/`：

- `yeario-agent-appicon.png`
- `yeario-agent-launch.png`
- `yeario-agent-wallpaper-light.png` / `-dark.png`
- `yeario-agent-seed-*.jpg` ×3
- `yeario-agent-export-frame.png`
- `yeario-agent-retry.png`

### 落盘脚本（主路径）

```bash
cd output/Yeario-Swift/Yeario
python3 h5/scripts/apply_agent_assets.py   # cover 裁剪 + 锁定尺寸 + pngquant/JPEG
```

- **勿**用 `image_compress` 缩放 Launch/AppIcon 像素
- Launch/壁纸 pngquant 后约 460–490KB，尺寸仍 1125×2436

### Fallback（已弃用生产）

`h5/scripts/render_yeario_assets.py` — Pillow 程序化绘制，仅 Agent 不可用时的占位。

## 三、工程接入（编组 A / H / I）

| 模块 | 变更 |
|------|------|
| `project.yml` | `assets/media_ae_raster_fu` resources · `LaunchPlaceholder` in UILaunchScreen |
| `LaunchBackground.colorset` | light `#F0FDFA` / dark `#042F2E` |
| `AccentColor.colorset` | `#0D9488` / dark `#14B8A6` |
| `xy_seed_assets_pu.swift` | 注册 3 seed 文件名 |
| `bd_file_vault_jm.swift` | Bundle 搜索 `assets/media_ae_raster_fu` |
| `h5/src/lib/ambientWallpaper.ts` | 双主题 Native 壁纸 · Bridge 加载 · 系统深浅色监听 |
| `App.vue` / `SplashView.vue` | 壁纸层 · `shellReady` 后触发 |
| `vite.config.ts` | dev `/wallpaper` → Native raster 目录 |
| `defaultSeed.ts` | 3 条演示日记 + seed 配图路径 |
| `本包资源布局.json` / `image_prompts.json` | 4 slot + 登记 |

## 四、易错点对照

| 项 | 处理 |
|----|------|
| Launch Native 单份 | 仅 `launch_placeholder.imageset`；登记 `native:Assets.xcassets/...` |
| 壁纸 Native 分发 | CDN 不含壁纸；真机须重装 iOS 包 |
| Bridge 背景 | `mediaServe`/`readFile` → blob/data URL；禁 CSS custom scheme |
| Seed 编组 I | `ye_seed_bundle_uv/` + `xpdc_photos_seed_xi/` Documents 前缀 |
| xcodegen | 改 resources 后已跑 `xcodegen generate` |

## 五、未做 / 待续

- `photoPath` 在 Yearbook/Detail UI 缩略图展示（路径已 seed，UI 未接）
- Git commit 未执行

## 六、验证

```bash
sips -g pixelWidth -g pixelHeight ios/Yeario/Assets.xcassets/AppIcon.appiconset/AppIcon.png
sips -g pixelWidth -g pixelHeight ios/Yeario/Assets.xcassets/LaunchPlaceholder.imageset/launch_placeholder.png
```

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]]
- 对照：[[Meowio/h5-shell-pipeline-Meowio-iOS资源与Welcome漫画引导-20260717]] · [[Peopio/h5-shell-pipeline-Peopio-Agent生图与Native配图-20260717]]
- 提纯：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]]
