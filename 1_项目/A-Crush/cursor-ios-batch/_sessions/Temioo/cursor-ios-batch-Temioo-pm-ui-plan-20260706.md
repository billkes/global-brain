# Temioo PM+UI Phase 1 交付摘要

> 日期：2026-07-06  
> 包：`output/Temioo-Flutter/Temioo/`  
> 主题：桌游夜烘焙 · 烤箱温度校准日志 + 核查清单

## 交付物

- `功能文档.md` — 25 屏 Screen Inventory；MobX+MVC；Heat00–18 IAP；Free tier 3；Data Contract + Routing
- `视觉蓝图.md` — V2 深度（Overlay/Dialog/Export/List/Form/IAP canon）
- `本包视觉锁.json` — overlayTokens + exportCards(2) + formFieldSpec.hintUsesSameToken
- `本包登记信息.json` — registry keys + codeAntiCorrelation.dartCodePrefix=tciz
- `产包计划.md` / `审计计划.md` / `资源计划.md`
- 法律协议 + `Temioo - Quiet & Gauge.md` + `默认内容列表.json`

## PM Deck 落地

| 卡 | 实现锚点 |
|----|----------|
| primaryUserGoal 批量排序 | Archive Reorder Mode + `archive_sort_order_v1` |
| inputModality 拖拽排序 | LongPressDraggable on mosaic tiles |
| mainListLayout 马赛克 | Archive Tab 2-col irregular spans |
| signatureFeature 标签云 | `/archive/tags` + `tag_frequency_v1` |
| monetizationHook 网格/指南 | Grid Settings + Guide Settings 金币解锁 |
| emptyStateTone 结构引导 | `empty_tciz_gauge_guide.png` 纯 raster |

## Designer Deck 落地

Mist aqua + graphite tokens；侧浮 preset chips；Recoleta 标题；compact 3-tab；gradient mesh shell；momentum scroll；papercut Icons 叠影。

## 跨项目提示

1. **前缀自检**：权威 `dartCodePrefix=tciz`，asset root `assets/img_ciz_lane_pg/` — 见 [[2_领域/iOS-Flutter-开发/cursor-ios-batch-Temioo-pm-ui-plan-prefix-align-20260706]]
2. **烘焙导出卡**：固定浅色 frame 内文字色，勿随 App dark `onSurface` 走（同 Steepo/Swaioo）
3. **375pt chip 行**：Calibrate 双行 horizontal scroll 为 Layout Risk 必检项

## Programmer 阶段（2026-07-06）

- 全量实现：`flutter pub get` + `flutter analyze` 0 errors
- 详见 [[2_领域/iOS-Flutter-开发/cursor-ios-batch-Temioo-programmer-20260706]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]]
