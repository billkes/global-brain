# Seriyy 详情页 · Keeps 弹层 · 空态 · 壁纸 · Seed 配图

> 2026-07-16 · 包：Seriyy · `h5_swift_shell` · Vite `:5174` 真机调试

## 会话摘要

本轮在 Seriyy H5 上完成 **Vault Usage 详情**、**Keeps 编辑流**、**数据清理语义**、**Album Board / Vault 列表展示**、**空态**、**氛围壁纸替换**、**默认可编辑 keeps 真实配图** 等收尾。

---

## 1. Vault Usage 详情页（`/usage/:id`）

### 诉求

- 去掉「抄来的」多层白卡片壳，改为开放流式排版
- 顶栏 / Hero 标题不要近白色（深色模式继承 `--turcd-fg`）
- Keep timeline **不展示缩略图**（卡顿），只显示 label + 日期 + 标签

### 落地

| 项 | 做法 |
|----|------|
| 布局 | `.vault-usage__*` 开放分区：Hero / 环图指标 / Activity 分割线 / 时间线 |
| 顶栏 | `.vault-usage-page > .c-turcd-topbar` 半透明 + 标题固定 `#1E3A5F` |
| 时间线 | `.vault-usage__keep-row` 可点击按钮，无 `loadThumbs` |

**文件**：`VaultUsageView.vue`、`app-pages.css`

---

## 2. Keep 详情弹层 + Tab1 Quick Collect 对齐

### 诉求

点击 timeline 项 → **自下而上全宽**弹层；含图片切换/空态/移除、label、描述、自定义录音控件。Tab1「Quick collect」走同一套，不再 `window.prompt`。

### 落地

| 组件 | 职责 |
|------|------|
| `KeepDetailSheet.vue` | 全宽 bottom sheet；新建/编辑 keep |
| `KeepAudioControl.vue` | Record / Re-record / Remove + `AudioPlayer` 播放 |
| `updateItem()` | `store/data.ts` 支持编辑保存 |

**文件**：`KeepDetailSheet.vue`、`KeepAudioControl.vue`、`QuickCollectSheet.vue`、`VaultUsageView.vue`

---

## 3. TabBar 长按「风味」

**根因**：Tab 用 `<a href="#">`，WKWebView 长按触发链接拖出/菜单。

**修复**：`TabBar.vue` 改 `<button>`；`app-pages.css` / `global.css` 补 `touch-callout` / `user-drag` 禁令。

---

## 4. 清理数据 vs 首次安装 seed（铁则）

### 现象

Settings 清数据后，进 Gallery 又出现演示 keeps。

### 根因

`clearAllData()` 删掉 `turcd_bootstrap_v1` → `ensureBootstrapData()` 当首次安装重新 `resetCollectionToDefaults()`。

### 修复

| 场景 | 行为 |
|------|------|
| **首次安装** | `resetCollectionToDefaults()`：系列 + 9 条演示 keeps + pins + wallet |
| **用户清数据** | `resetCatalogShellAfterClear()`：保留系列壳、清空 keeps/pins、wallet 归零；**bootstrap 保持 true** |
| **bootstrap 已 true 但 series 空** | `ensureBootstrapData()` 仅恢复 catalog shell，不灌 keeps |

**文件**：`defaultSeed.ts`、`data.ts`（`clearAllData`）

---

## 5. Album Board · Vault 列表 · 空态

### Album Board

- `itemsToVaultTiles`：**仅真实 keeps**，删除「无 item 时用系列占位铺满」fallback
- `createTileElement`：异步加载 keep 图，无图回退 `seriesCoverPath`
- `HubView`：`bus.on('clear')` 时 remount vault

### Vault 列表（Tab2）

- `VaultSeriesCover.vue`：优先**最新 keep 配图**，否则系列默认封面；**不改 Tab1** `SeriesCoverThumb`
- 筛选无结果 / 全空：`seriyy-empty` 空态块

### Gallery Spotlight 空态

- `spotlightSeries()` 仅含 **有 keeps** 的专辑
- Spotlight 0 条时显示空态 + Quick collect CTA

**样式**：`gallery-hub.css` → `.seriyy-empty*`

---

## 6. 氛围壁纸（用户自生成）

用户另路生成 light/dark 本子风背景，替换：

- `ios/Seriyy/assets/xz_surface_raster_gu/seriyy-stage-wallpaper-{light,dark}.png`
- 同步 `h5/public/wallpaper/`
- 尺寸 1125×2436，`pngquant` 压缩

---

## 7. 默认可编辑 keeps 真实配图（Agent）

### 诉求

为 **Tab2 可更改的默认 keeps**（非 init 不可改 catalog）各绑真实图；同系列多条 keep 不再共用一张 `seed_*_01`。

### 落地

| 步骤 | 内容 |
|------|------|
| 生成 | Agent `GenerateImage` ×9（coffee×2、cat×2、sky、food×2、door、plant） |
| 落盘 | `ios/Seriyy/tax_seed_bundle_bo/seed_*.jpg`（720 JPEG） |
| 绑定 | `defaultSeed.ts` 每条 `mk(..., photo)` 独立路径 |
| Native | `mzzm_seed_assets_ta.swift` 增 `seed_coffee_02` 等；**覆盖写** Documents（非 skip-if-exists） |
| 封面 | `design_assets/series-covers/seriyy-cover-*.jpg` 同步 `_01` |
| 校验 | `h5/scripts/render_seed_assets.py` |

**注意**：演示 keeps 仅**首次安装**注入；要看新图需**卸载重装**（清数据不会重灌 keeps）。

---

## 关键路径

```
Seriyy/h5/src/views/VaultUsageView.vue
Seriyy/h5/src/views/VaultView.vue
Seriyy/h5/src/views/HubView.vue
Seriyy/h5/src/components/KeepDetailSheet.vue
Seriyy/h5/src/components/KeepAudioControl.vue
Seriyy/h5/src/components/QuickCollectSheet.vue
Seriyy/h5/src/components/VaultSeriesCover.vue
Seriyy/h5/src/components/TabBar.vue
Seriyy/h5/src/store/defaultSeed.ts
Seriyy/h5/src/store/data.ts
Seriyy/h5/src/lib/galleryHub.ts
Seriyy/h5/src/lib/hubSpotlight.ts
Seriyy/ios/Seriyy/tax_seed_bundle_bo/
Seriyy/ios/Seriyy/assets/xz_surface_raster_gu/
```

## 验证

1. 卸载重装 → Vault 9 keeps 各不同配图；Tab2 封面跟最新 keep
2. Settings 清数据 → Spotlight 空态；Vault 系列壳在、keeps 空；不再自动灌演示数据
3. Usage 详情 → timeline 无图；点条目弹 KeepDetailSheet
4. TabBar 长按无链接拖出
5. 杀 App 重开 → 新壁纸生效

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Seriyy]]
- 相关：[[2_领域/cursor-ios-batch-流水线/h5-default-seed-bootstrap未挂载-pitfalls-20260713]]
- 相关：[[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]
- 相关：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
- 相关：[[Seriyy/h5-shell-pipeline-Seriyy-VaultUsage美化与顶栏遮挡-20260716]]
