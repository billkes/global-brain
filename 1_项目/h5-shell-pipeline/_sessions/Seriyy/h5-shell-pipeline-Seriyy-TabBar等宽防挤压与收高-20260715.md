# Seriyy TabBar 等宽防挤压与收高

## 现象

底部浮动胶囊 Tab 切换时，选中项把左右项「挤开」；整条栏垂直方向偏胖。

## 根因

`app-pages.css` 选中态改了布局尺寸：

- inactive：`min-width: 56px` + `padding: 8px 10px`
- active：`min-width: 82px` + `padding: 10px 22px`
- `transition` 含 `padding` → 切换时邻居被推开
- 外层 `padding: 12px` + `min-height: 58px` → 视觉过厚

## 修复

1. 四项 `flex: 1 1 0` + 相同 padding，选中只改背景/字色/阴影
2. 去掉 active 的 min-width / padding 放大；transition 不再动 padding
3. 收紧：栏 `padding: 5px 6px`，项 `5px 4px 7px`，图标 20，`--turcd-tabbar-height: 52px`

## 文件

- `Seriyy/h5/src/styles/app-pages.css`
- `Seriyy/h5/src/styles/global.css`
- `Seriyy/h5/src/components/TabBar.vue`
- `Seriyy/h5/src/styles/interactions.css`

## Gallery Stage 跟进（同日）

- Spotlight：横向滚动 → **双列网格换行**（`grid-template-columns: repeat(2, 1fr)`），封面 `aspect-ratio: 4/3`
- 区块间距放宽：hero / KPI / section head / 页边距

文件：`gallery-hub.css` · `global.css`（hub-page padding）

## Spotlight 三列 + 详情宣传（同日）

- Spotlight 改 **一行三列**（方图）
- 点击 → `/series/:id` 详情页：世界科普文案 + 拍摄指引；沉浸顶图穿状态栏
- 新增：`SeriesDetailView.vue` · `lib/seriesPromo.ts`（overview / facts / shootTips / collectHint）

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Seriyy]]
