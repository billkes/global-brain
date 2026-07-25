# Naiioo · Inspiration 三段式列表美化

> 2026-07-08 · h5_shell · Inspiration 页 pin/saved/browse 分区与视觉精修

## 背景

Inspiration 页原先 pinned 条、已保存 reference 与种子模板混在同一 masonry 流中，层级不清；pinned 卡片尺寸偏小，saved 与 browse 无视觉区分。

## 方案

页面拆为三段，自上而下：

| 区块 | 数据源 | 交互 |
|------|--------|------|
| **Pinned Highlights** | `store.stylePins` → `getPinnedRefs()` | 点击 `ref-detail` |
| **Saved Looks** | `store.references` 经 style/filter/search | 点击 `ref-detail`；与 pinned 去重 |
| **Browse Ideas** | `SEED_DESIGNS` 经 style chip | 点击 `design-detail` → Save to Ledger |

规则：

- 搜索**仅**过滤 Saved Looks
- Style chip 同时过滤 Saved 与 Browse
- Pinned 不参与搜索/style 隐藏（始终展示 highlight strip）
- Saved 区已 pin 项从 masonry 去重，避免与顶部 strip 重复

## 实现

### `zsnar_core.js`

新增辅助函数：

- `inspirationSectionHead(title, count, note)` — 区块标题 + 数量 badge
- `refMediaHtml` / `pinnedCardHtml` / `savedTileHtml` / `browseTileHtml`
- 重组 `renderInspiration()`：`c-zsnar-insp-section--pinned|saved|browse`

Saved 卡：`Saved` badge + style chip；Browse 卡：`Preview` 标签 + style 副标题。

### `zsnar_baseline.css`

- `.c-zsnar-insp-section*` 区块头与分隔线
- `.c-zsnar-masonry--saved` / `--browse` 双样式（边框、透明度、比例）
- Pinned strip 加大（168×112 图、pin 角标、style chip）
- Chip row 在 Inspiration 页 sticky

## 约束遵守

- 未改路由、storage、overlay 栈
- 保留 `c-zsnar-*` kit 类与 H5 L0 reset（无 scrollbar 回归）
- `data-action` 不变：`ref-detail` / `design-detail`

## 涉及文件

```
Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js
Naiioo/assets/zsnar_vault/zsnar_baseline.css
```

## 验收

- [ ] Pinned strip 仅展示已 pin 的 saved looks
- [ ] Saved / Browse 分区标题与数量正确
- [ ] 搜索只影响 Saved 区
- [ ] Style chip 同时过滤两区 masonry
- [ ] Saved 点击进详情可 Pin/Unpin；Browse 进详情仅 Save to Ledger

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
