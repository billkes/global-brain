# Seriyy H5 弹层层级 · Album Board 小数据 · 全站点击反馈

## 背景

Gallery / Quick Collect / Album board 交互打磨：第二层媒体选择被遮挡、少量 tile 滑动时整屏重载、可点击区域缺少统一按压反馈。

---

## 1. Quick Collect → MediaSourceSheet 层级不够

### 现象

Quick Collect 选 album 后，「Take Photo / Choose from Library」弹窗被「Pick an album」遮罩挡住。

### 根因

| 层 | 类名 | 原 z-index |
|----|------|------------|
| Quick Collect 遮罩 | `.quick-collect-veil` | 120 |
| 媒体选择 | `.c-turcd-media-sheet` | 110 |

第二层低于第一层。

### 修复

对齐全局 token（`global.css` 已定义）：

- `.quick-collect-veil` → `var(--turcd-z-sheet, 130)`
- `.c-turcd-media-sheet` → `var(--turcd-z-media, 200)`

### 文件

- `Seriyy/h5/src/styles/gallery-hub.css`
- `Seriyy/h5/src/styles/app-pages.css`

---

## 2. Album Board 数据少时滑动「动态重载」

### 现象

仅 6 条 keep 时，上下拖动画布，tile 闪动、封面像被重新加载。

### 根因

`galleryHub.ts` 对所有数据量启用：

1. **`wrapToViewport`** — 环形平铺，tile 绕回视口另一侧
2. **`syncVisibleTiles`** — 视口外卸载 DOM、进入时 `createTileElement` + `loadTileCover` 重建

数据少时 period 小，稍滑动即跨 wrap 阈值 → 卸载/重建循环。

### 修复

- 常量 `INFINITE_WRAP_MIN_TILES = COLS * 3`（15）
- **< 15 条**：关闭环形 wrap，直接 `logicX + panX`；始终挂载全部 tile，不做视口裁剪
- **≥ 15 条**：保留原无限平铺 + 视口裁剪
- 小数据居中用 **`contentBounds`**（实际内容宽高），不用满 5 列 `gridPeriod`

### 文件

- `Seriyy/h5/src/lib/galleryHub.ts`

### 验证

Hub → Enter album board → 6 条数据上下拖，tile 稳定跟随，无整屏闪动。

---

## 3. 全站可点击位置按压反馈

### 范围

在 `interactions.css` 统一 touch-first 反馈（scale + 亮度/背景，`prefers-reduced-motion` 关闭动画）。

**原已覆盖**：TabBar、TopBar、主按钮、Chip、Settings 行、Vault/Spotlight/Export 卡片、Store 包、Media Sheet、Plaza 动作、Pin 等。

**本次补齐**：

| 区域 | 选择器 |
|------|--------|
| Quick Collect 专辑行 | `.quick-collect-chip` |
| Keep 详情 | `.keep-detail-photo__nav` / `__btn` |
| 语音笔记 | `.keep-audio__btn` |
| 音频播放 | `.c-turcd-audio-player__play` / `__track` |
| Vault 时间线 | `.vault-usage__keep-row` |
| 法律弹窗关闭 | `.c-turcd-legal-close` |

Scoped 组件内同步 `:active`（Vue scoped 优先级）：`KeepDetailSheet.vue`、`KeepAudioControl.vue`、`AudioPlayer.vue`。

### 文件

- `Seriyy/h5/src/styles/interactions.css`
- `Seriyy/h5/src/styles/global.css`（legal close transition）
- `Seriyy/h5/src/styles/app-pages.css`（keep-row transition）
- `Seriyy/h5/src/styles/gallery-hub.css`（quick-collect-chip tap）
- 上述三个 Vue 组件 scoped 样式

---

## 关联会话（同包近期）

- [[Seriyy/h5-shell-pipeline-Seriyy-VaultUsage美化与顶栏遮挡-20260716]]
- [[Seriyy/h5-shell-pipeline-Seriyy-TabBar等宽防挤压与收高-20260715]]

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Seriyy]]
