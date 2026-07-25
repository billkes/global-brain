# cursor-ios-batch-Naiioo-Insights 页面丰富美化-20260708

## 背景

用户在模拟器截图中指出 `Insights` 页面内容太少：顶部仅有 3 个 KPI、一行 `This Month` 与 `Export Stats Card`，下半屏大面积空白。

## 处理

| 项 | 说明 |
|----|------|
| 页面入口 | `Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js` 的 `renderInsights()` |
| 样式入口 | `Naiioo/assets/zsnar_vault/zsnar_baseline.css` 的 KPI / Insights 相关 `c-zsnar-*` class |
| 新增内容 | 月度 Hero、精致 KPI、This Month 卡、Style Mix、Shade Palette、Recent Trail、Next Steps |
| 空态处理 | `0 sessions` 时仍展示 starter palette、首访引导和操作卡，避免页面空白 |
| 行为保持 | 保留原 hash 路由、`export-nav` 导出入口、`/ledger/new` 与 `/inspiration` 导航 |
| 合规边界 | 未改 L0 reset；未动 Legal、Bridge、IAP 与 overlay stack |

## 验证

- `node --check "Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js"` PASS。
- `ReadLints` 检查 `zsnar_core.js`、`zsnar_baseline.css` 无报错。

## 经验

H5 `Insights` 这类低数据页面不能只依赖真实记录列表，否则初装态会显空。可用主题 starter palette、趋势占位、操作引导和导出卡片入口撑起首屏，同时保持数据真实区在有记录后自然替换。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
