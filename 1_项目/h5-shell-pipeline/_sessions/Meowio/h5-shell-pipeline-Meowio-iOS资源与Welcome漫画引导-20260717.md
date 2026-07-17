# Meowio — iOS 壳资源 · Welcome 漫画引导 · 门闸 UI

> 日期：2026-07-16 ~ 2026-07-17  
> 包：`output/Meowio-Swift/Meowio` · batch TEST-0714 · `h5_swift_shell`

## 背景

用户要求按 Letioo 做法生成工程内 iOS 品牌/壁纸/Seed 图，并遵循编组 A/C/F/H/I/J/L 等加工 checklist。后续多轮迭代 Welcome 引导页为游戏漫画风，并修复布局与音效问题。

## 一、iOS 壳资源（编组 A / H / I）

| 资源 | 路径 | 尺寸 | 备注 |
|------|------|------|------|
| AppIcon | `ios/Meowio/Assets.xcassets/AppIcon.appiconset/` | 1024×1024 | 视觉锁橘纹猫 · ≤300KB |
| Launch | `LaunchPlaceholder.imageset/launch_placeholder.png` | 1125×2436 | v2 缩小 Logo/文案 · 501KB 保尺寸 |
| 浅色壁纸 | `ios/Meowio/assets/kr_raster_vault_mv/meowio-stage-wallpaper-light.png` | 1125×2436 | |
| 深色壁纸 | `meowio-stage-wallpaper-dark.png` | 1125×2436 | |
| Retry | `nwmkh_panel_retry_offline.png` | 320×240 | |
| Seed ×3 | `brm_seed_bundle_jw/seed_polaroid_*.jpg` | 600×800 | sanctuary/play/calm |

**配置**：`project.yml` 增加 `assets/kr_raster_vault_mv` resources · `ndxy_seed_assets_hz.swift` 注册 seed 文件名 · `defaultSeed.ts` 预置 polaroid + `photos/seed/` 路径 · `StudioView` 缩略图 `resolvePhotoDisplayUrl` · `h5/public/assets/img` 软链 SeedBundle

**母版备份**：`design_assets/boot-brand/`

## 二、AccentColor / LaunchBackground

| 资源 | 变更 |
|------|------|
| AccentColor | 厂包青 → 视觉锁 `#FF7E36` / dark `#FF9A5C` |
| LaunchBackground | universal 默认深 `#1A1412` · light `#FCF8F2` · dark `#1A1412` |

## 三、Tab 顶栏留白（Sanctuary 等）

**根因**：`TabLayout` 同时叠 `page-stack` + `page-shell--game`，顶部 padding 双计。

**修复**：五 Tab 页去掉 `class="page-stack"` · `game.css` 统一 `page-shell--game` padding · appbar 高 60px

## 四、Welcome 漫画引导（编组 D 合规）

### 流程

1. **Phase comic**：3 章 × 4 格漫画条，格依次弹出 → 全部出完才显示 Next  
2. **Phase gate**：协议勾选 + Enter Sanctuary · LegalOverlay 弹窗

### 视觉演进

| 轮次 | 内容 |
|------|------|
| v1 | 单幅 SVG + 点按推进 |
| v2 | 不规则梯形 clip-path 叠放 |
| v3 | 参考条漫：网格纸底 · 2×2 黑框 · 气泡/拟声 · 中间 bridge 文案 |
| v4 | 共用 `meow-cat-sit` / `meow-cat-face` SVG · 三角耳/胡须/条纹/蓝领结 |
| v5 | 欢迎门闸居中猫重绘 + float-bob |

### 交互

- 底部 **猫猫奔跑进度条**（3 章进度）
- **Prev**（第 2 章起）+ **Next** 并排；Prev 固定 96px（覆盖全局 `btn-* { width:100% }`）
- **Web Audio** `comicSfx.ts`：每格弹出短音 · 首触解锁 AudioContext（iOS WKWebView）

### 关键文件

- `h5/src/views/WelcomeView.vue` · `WelcomeView.logic.ts`
- `h5/src/components/ComicTrapFrame.vue`
- `h5/src/lib/comicSfx.ts`
- `h5/src/styles/game.css`（`.manga-page` · `.manga-strip` · `.welcome-comic__nav`）

## 五、坑点摘要

| 现象 | 根因 | 修复 |
|------|------|------|
| Launch 压缩后尺寸错 | `image_compress` 缩放像素 | pngquant 保 1125×2436 / 1024×1024 |
| Prev 挤掉 Next | `.btn-secondary-clay { width:100% }` | `.welcome-comic__nav` 内覆盖 width |
| 「音效」无感知 | 仅 DOM 拟声字，无音频 | Web Audio + 触摸解锁 |
| 漫画不像猫 | 椭圆堆叠 | 统一 tabby SVG 组件 + 门闸大图 |

## 六、验证

```bash
cd output/Meowio-Swift/Meowio/h5 && npm run build:deploy
sips -g pixelWidth -g pixelHeight ios/Meowio/Assets.xcassets/AppIcon.appiconset/AppIcon.png
sips -g pixelWidth -g pixelHeight ios/Meowio/Assets.xcassets/LaunchPlaceholder.imageset/launch_placeholder.png
```

冷启动清数据 → Splash → Welcome 漫画 3 章 → 协议门闸 → Sanctuary。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
- 关联：[[Meowio/h5-shell-pipeline-Meowio-H5商店Native启动资源-20260717]] · [[Meowio/h5-shell-pipeline-Meowio-preview.tabs游戏风与p8同步-20260716]]
- 编组：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]] · [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组D-H5首屏合规/SKILL]] · [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组I-默认首发数据/SKILL]]
