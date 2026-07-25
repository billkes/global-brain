# cursor-ios-batch-Naiioo-ExportPreview 缩放滚动与海报卡-20260708

## 背景

Export Preview 页出现三类问题：

1. **预览裁切**：1080×1350 SVG 在 `.c-zsnar-export-preview` 内未缩放，配合 `overflow:hidden` 只显示左侧金边一条。
2. **视觉弱**：frame 正常后卡片内容仍偏空，缺少海报式冲击。
3. **无法滚动**：Hero + Live Preview + meta chips 超出视口，底部 Visits/Top style/Salons 被固定 footer 遮住且页面滚不动。

## 根因

| 现象 | 根因 |
|------|------|
| 背景/frame 显示不全 | 容器有 `aspect-ratio` 但缺 `.c-zsnar-export-preview svg { width/height:100% }` |
| 卡片内容单薄 | 早期 `buildSummarySvg` 仅三行文字；后续虽丰富但需对齐 frame 内安全区 |
| 底部内容不可达 | `display:flex` + `height:100dvh` 写在同一 scroll 容器上，WKWebView 内 `overflow-y:auto` 失效；footer 高度大于 `--footer-pinned-h-tall` |

## 修复

### SVG 缩放（WYSIWYG 不变）

- `zsnar_baseline.css`：`.c-zsnar-export-preview { width:100%; aspect-ratio:4/5 }` + 内部 `svg` 100% 填满。
- `preloadExportFrame()` 启动 `Promise.all` 等待；`/export/preview` `afterMount` frame 未就绪时 `refreshExportPreviewNode()`。

### 海报卡 `buildSummarySvg`

- 大号 visit 数字（112px）+ Top mood 胶囊 + 三列 KPI tile。
- Style Mix 柱图、Shade Palette 色点、Salon 行、Naiioo 落款。
- 内容坐标对齐 frame 内安全区（约 y=176–1220）；柔光面板 `radialGradient` 垫底。
- 预览与 `handleExportSave` 仍共用同一 `buildSummarySvg()`。

### 页面美化

- 渐变 Hero + WYSIWYG badge、spotlight 背景、stage glow/rail、「Live preview」标签。
- 三列 meta grid + 免费次数 badge；footer 说明 + Save 按钮阴影。

### 滚动（去风味合规）

```css
.c-zsnar-page.c-zsnar-export-page {
  display: block;           /* 勿 flex 包住 scroll 容器 */
  height: 100dvh;
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
  touch-action: pan-y;
  scrollbar-width: none;    /* L0 隐藏滚动条 */
}
```

- 新增 `--zsnar-export-footer-h: 132px`，`padding-bottom` 按固定 footer（说明+按钮）计算。
- 去掉 `c-zsnar-page--sub`，加 `id="zsnar-scroll-main"`。

### 改动文件

- `output/Naiioo-H5/Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js`
- `output/Naiioo-H5/Naiioo/assets/zsnar_vault/zsnar_baseline.css`

## 验证

- `node --check zsnar_core.js` PASS
- 真机：预览完整 frame；可滚至 meta chips；Save 与预览一致

## 铁则（本包 Export）

1. **单 builder**：`buildSummarySvg` 同时服务 DOM 预览与 canvas 导出。
2. **SVG 必须响应式缩放**：内联 width/height 保留 1080×1350，CSS 负责 fit 容器。
3. **带 pinned footer 的子页**：scroll 容器用 `block + overflow-y:auto`，子层 `flex:1;min-height:0` 或独立 scroll-body；勿在 `.c-zsnar-page` 上 `display:flex`。
4. **frame 预加载**：`exportFrameDataUri` 异步，进预览页需二次刷新。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Stats导出卡片与月详情美化-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
