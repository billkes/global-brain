# Mockoo PM/UI Plan — 2026-07-06

## 包摘要

Mockoo - Steady & Revise：代购从业者多单设计稿版本与交付倒计时跟踪；Bloc + VIPER + shell_bay + hash_domain (`ytayi`)。

## 导航融合

- Designer deck：`Single stack + modal sheets only` → **无 BottomNavigationBar**
- PM 三 Tab：Orders / Journal / Archive → **112pt 色块 Header + Segment Pills + IndexedStack**
- 详情 push；编辑/筛选用 bottom sheet；Coin Store / Legal 全屏 push

## 差异化 deck 落地

| Deck | 实现要点 |
|------|----------|
| primaryUserGoal | Archive 三列网格收藏 lane/version/export |
| inputModality | Add Version Stamp 单选组 + 可选 remark |
| mainListLayout | Orders + Archive 均为 3 列 4:5 固定比例网格 |
| signatureFeature | 导出卡 layer 5 水印 stamp，WYSIWYG 同一 builder |
| monetizationHook | 高级 watermark style 首次 10 coins；导出本身 free×3 后 15 coins |
| emptyStateTone | 好奇心 teaser 单 raster，无 icon 双显 |

## 视觉 V2 要点

- exportCards 一条 flow：`multi_order_delivery_timeline` 1080×1350
- overlayTokens + formFieldSpec.hintUsesSameToken: true
- IAP：balance hero + 2 列 regular + promo 横滑，禁 ListTile 单列商店
- Motion：route/sheet 0ms；版本 flip card **220ms** 为唯一例外

## 产出文件

功能文档.md · 视觉蓝图.md · 本包视觉锁.json · 产包计划.md · 审计计划.md · 资源计划.md · 默认内容列表.json · Mockoo - Steady & Revise.md · 法律协议 ×2

## 导航

[[MOC-cursor-ios-batch]] · [[索引-Mockoo]]
