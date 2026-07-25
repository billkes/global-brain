# Naiioo · Inspiration 顶部安全区 · 种子配图 · S05 详情页丰富

> 日期：2026-07-08 · 包：Naiioo（h5_shell）· 产出：`output/Naiioo-H5`

## 现象

1. **Inspiration 顶栏**：搜索框「Search saved lo…」侵入状态栏，与系统时间/Wi-Fi 重叠
2. **列表卡片全灰**：种子款式（Mirror Chrome Oval 等）仅深灰渐变 + sparkle 占位，无真实图
3. **S05 详情页空洞**：Hero + 单 chip + 一句 desc + 底部 CTA，中间大面积留白

## 根因

| 项 | 说明 |
|----|------|
| 搜索栏布局 | `searchBar` 在 `<main class="c-zsnar-page">` **外**，文档流从 `y=0` 起算；`padding-top: calc(appbar-h + safe-top)` 只作用于 main 内部 |
| 种子图缺失 | `SEED_DESIGNS` browse 分支硬编码渐变 div，无 `<img>`；`资源计划.md` 明确种子灵感图不在 Phase 配图清单 |
| S05 未对齐蓝图 | `视觉蓝图.md` S05 要求 Meta row、Description 卡、Similar shades（`color_dot`）、Look details；`renderDesignDetail` 仅最小实现 |

WKWebView 顶部 safe area 注入（`applySafeArea` / `_injectzsSafeArea`）对 **fixed AppBar** 有效，但救不了 main 外的 searchBar。

## 修复

### 1. Inspiration 顶部安全区

- `renderInspiration`：将 `searchBar` 移入 `<main id="zsnar-scroll-main">` 首子元素
- `zsnar_baseline.css`：`.c-zsnar-page > .c-zsnar-searchbar { margin-top: 0; }`
- 同步 `zsnar_core.js` / `zsnar_render.js`

### 2. 种子灵感真图

- 新增 6 张 PNG：`zsnar_panels/zsnar_seed_{chrome_01,french_02,floral_03,minimal_04,seasonal_05,chrome_06}.png`（生成后 `sips -Z 720` 压缩）
- `SEED_DESIGNS` 增加 `image` 字段；`seedDesignImg()` + browse 改 `<img>`
- `renderDesignDetail` Hero 展示种子图；`image_prompts.json` 登记 6 个 `inspiration_seed` slot

### 3. S05 详情页丰富（对齐蓝图）

**种子数据扩展**：每条增加 `finish`、`shape`、`wear`、`salonHint`，加长 `desc`。

**新增 helper**（`zsnar_core.js`）：

- `detailSectionCard` / `shadeDotsSection` / `lookFactsSection`
- `designDetailHero` / `designDetailMeta` / `resolveSeedSource` / `formatSavedDate`

**页面结构**：

| 区块 | 内容 |
|------|------|
| Hero | 240px 图（种子 `image` / 收藏 `photoPath`） |
| Meta | style chip + salon tag / salonHint；收藏显示 Pinned + 保存日期 |
| Description | 分区标题 + 正文 |
| Look details | Finish / Shape / Wear 网格 |
| Similar shades | `c-zsnar-color-dot` 行 + hex 标签 |
| Footer | 种子「Save to Ledger」；收藏 Pin/Unpin + 说明文案 |

**样式**：`zsnar_baseline.css` 新增 `c-zsnar-detail-*` 系列。

## 涉及文件

```
Naiioo/assets/zsnar_vault/zsnar_baseline.css
Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js
Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_render.js
Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_seed_*.png（×6）
Naiioo/image_prompts.json
```

## 验收 Checklist

- [ ] Inspiration 搜索栏在 AppBar 下方，不压状态栏
- [ ] 种子 masonry 显示美甲实拍图，非灰占位
- [ ] S05 含 Description / Look details / Similar shades 三块
- [ ] 收藏详情显示 salonTag、保存日期、用户 photoPath（若有）
- [ ] Pin 按钮文案随状态切换，toggle 后 `router.dispatch` 刷新

## 关联

- 前序底部安全区：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-H5底部安全区与Tab图标-20260708]]
- 领域 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §1（WKWebView inset=0 须 Native 注入）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
