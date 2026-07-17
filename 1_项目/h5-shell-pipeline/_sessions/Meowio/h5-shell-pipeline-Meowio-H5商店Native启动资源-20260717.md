# Meowio — H5 商店/IAP · Native 启动资源 · Launch 屏

> 日期：2026-07-16 ~ 2026-07-17  
> 包：`output/Meowio-Swift/Meowio` · batch TEST-0714 · `h5_swift_shell`

## 背景

延续 preview.tabs 游戏风 H5 改造后，用户反馈：商店/IAP 需拆分、Profile 需美化、Native 占位图未进 Xcode、启动图先大后小/后偏小、Seed 拍立得带画框等。本会话完成 H5 业务拆分、壳资源同步与 Launch 屏一致性修复。

## 一、H5 业务（商店 vs IAP · Profile）

| 项 | 实现 |
|----|------|
| **Snack Shop** | `shopCatalog.ts` 临时零食 · Catmint 购买 · Sanctuary 零食袋消耗 |
| **Catmint IAP** | `iapCatalog.ts` Meow00–Meow18（12 常规 + 7 促销）· VIP + 真钱金币包 |
| **永久商品** | Shop 卖品种皮肤（ragdoll/british/tuxedo）+ 配饰（bowtie/wizard_hat/sunglasses） |
| **Profile** | CatRig 预览 hero · 品种/配饰 tile · 购买仅在 Shop 扣币 |
| **样式** | `game.css` · `GameAppBar` · 五 Tab 对齐 `_preview/meowio-tabs-preview.html` |

**关键文件**：`StoreView.vue` · `ProfileView.vue` · `shopCatalog.ts` · `iapCatalog.ts` · `data.ts` · `game.css`

## 二、Native 壳资源（boot-brand → Xcode）

### 现象

- `design_assets/boot-brand/` 在 Xcode 不可见（设计稿暂存，非 Bundle 路径）
- 根目录 `assets/kr_raster_vault_mv/` 与 `ios/Meowio/assets/kr_raster_vault_mv/` 双份，前者易仍是 PLACEHOLDER 条纹图
- 离线重试弹窗未加载 `nwmkh_panel_retry_offline.png`，仅用 SF Symbol

### Canonical 路径

| 资源 | 工程路径 |
|------|----------|
| App Icon | `ios/Meowio/Assets.xcassets/AppIcon.appiconset/` |
| 启动图 | `ios/Meowio/Assets.xcassets/LaunchPlaceholder.imageset/` |
| 壁纸 / retry | `ios/Meowio/assets/kr_raster_vault_mv/`（`project.yml` resources） |
| Seed 拍立得 | `ios/Meowio/brm_seed_bundle_jw/`（固定路径 · 编组 I） |

### 代码改动

| 文件 | 变更 |
|------|------|
| `gndm_file_vault_ta.swift` | `KtvBundleMediaMk` 增加 `assets/kr_raster_vault_mv` 搜索 + `image(forBundledFilename:)` |
| `voje_web_view_controller_ou.swift` | 错误态加载 `nwmkh_panel_retry_offline.png` · Launch Veil 缩放/背景 |
| `gh_app_entry_ut.swift` | `launchBackgroundColor` 对齐 `LaunchBackground` |
| `LaunchPlaceholder.imageset` | `@3x` 1125×2436 |
| `LaunchBackground.colorset` | 浅/深统一 `#1A1412`（与启动图底色一致） |
| `project.yml` / `Info.plist` | `UILaunchScreen` + `UIImageName: LaunchPlaceholder` |

同步说明：`design_assets/boot-brand/README.md`

## 三、Seed 拍立得「画框」

**非 bug**。`image_prompts.json` prompt 含 `polaroid lifestyle photo`，AI 出图自带拍立得白边（下宽留白）。H5 Photo wall 的 `.wall-tile` 可能再叠 UI 边框 → 「框套框」。若要纯猫图需改 prompt 去 `polaroid` 或裁白边。

## 四、Launch 屏：先大后小 → 再偏小

### 4.1 先大后小（已修）

| 层 | 缩放 | 问题 |
|----|------|------|
| 系统 `UILaunchScreen` | 居中等比（类似 fit） | 整图可见 |
| Native `LaunchVeil` | 曾用 `scaleAspectFill` | 裁切放大中间 icon |

**修复**：Veil 改 `scaleAspectFit` · imageset 改 `@3x` · Window/Veil 背景 `LaunchBackground` · 与系统层一致。

### 4.2 仍偏小（非比例 bug）

| 设备 | 屏比 | 与 1125×2436 比 |
|------|------|----------------|
| iPhone 16 Plus | 0.4614 | fit 缩放 **1.147×**，可铺满 |
| 启动图 | 0.4618 | 比例匹配 |

**根因**：PNG 画布内 Logo+文案仅占 ~25% 高度，上下大量深色留白；`aspectFit` 忠实展示整画布 → 品牌显小。

**修复**：PIL 裁切 y:680–1580 内容带，等比放大回 1125×2436，覆盖 `launch_1125x2436.png` 与 `launch_placeholder.png`。更新 `image_prompts.json` prompt：Logo ~70% 宽、minimal margin。

## 五、验证

```bash
cd output/Meowio-Swift/Meowio/h5 && npm run build
cd output/Meowio-Swift/Meowio && xcodegen generate
# Xcode ⇧⌘K Clean Build → 冷启动看 Launch 无跳变 · 断网看 retry 插图
```

## 六、未做 / 备注

- 未 git commit（用户未要求）
- 氛围壁纸 `meowio-stage-wallpaper-*.png` 已进 Bundle，H5 侧引用待产品确认（与 Dawnii Bridge fetch 模式同类）
- Seed 拍立得若要去框需重跑 `image_prompts` 或改 prompt

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- Launch 单份真源：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Launch-Native单份真源-20260713]]
- 启动时序 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- 壳配图 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]]
- 对照包：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
