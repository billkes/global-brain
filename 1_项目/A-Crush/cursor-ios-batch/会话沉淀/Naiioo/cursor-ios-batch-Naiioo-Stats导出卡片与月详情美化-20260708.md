# cursor-ios-batch-Naiioo-Stats 导出卡片与月详情美化-20260708

## 背景

用户反馈 `#/insights/month/:yyyyMm` 月详情页内容空洞（仅临时柱状图 + 3 个 chip + 底部 Export 按钮），Export Preview 卡片简陋，且要求**导出效果与预览一致（WYSIWYG）**。

## 处理

| 项 | 说明 |
|----|------|
| 唯一卡片生成器 | `buildSummarySvg(data)` — 预览 DOM 与 `handleExportSave` 保存 PNG 共用同一 SVG |
| 数据聚合 | `aggregateMonth()` 扩展 `styleMix`、`weeklyBars`、`salonCount`、`topSalon`；新增 `monthSessionList` / `monthStyleCounts` |
| SVG 卡片 | Art Deco 渐变底 + 金框 overlay、三 KPI、五类 Style Mix 柱图、四色 Shade Palette、Salons Visited、品牌落款 |
| 月详情页 | `renderMonthDetail()`：Hero、KPI、Visit Rhythm、Style Mix、Shade Palette、Recent Visits、内嵌 Export Preview 迷你卡 |
| 导出预览页 | 沿用 `c-zsnar-export-page` 结构；meta 增加 Salons chip |
| 帧图异步 | `afterMount` 对 `/export/preview` 与 `/insights/month/:yyyyMm` 在 `preloadExportFrame()` 完成后 `refreshExportPreviewNode()` |
| 样式 | `zsnar_baseline.css` 新增 `c-zsnar-month-*`、`c-zsnar-export-stage--compact` |

### 改动文件

- `output/Naiioo-H5/Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js`
- `output/Naiioo-H5/Naiioo/assets/zsnar_vault/zsnar_baseline.css`

## 验证

- `node --check zsnar_core.js` PASS

## 经验

1. **Export 场景必须单源渲染**：预览用 HTML 包一层 SVG、保存再调 `buildSummarySvg()` 转 canvas，才能避免「预览一套、相册一套」。
2. **月详情与 Insights 主 Tab 分层**：主 Insights 已有 Hero/KPI/区块；月详情应复用 `insightsSection` + 同款数据聚合，并内嵌迷你 export stage 作 WYSIWYG 暗示。
3. **`exportFrameDataUri` 异步**：首屏 SVG 可能缺 frame；需在 frame preload 后刷新 `#zsnar-export-preview` innerHTML。
4. **空数据月**：Style Mix / Weekly 用 starter 占位（与 Insights 空态策略一致），避免无 session 时页面再次显空。

## 合规

- 未改 L0 baseline reset、Legal、overlay stack、Bridge
- 交互仍用 `c-zsnar-btn` + `data-action`；未引入裸 styled 控件

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
