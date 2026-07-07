# IAP 导出免费额度 vs 水印样式解锁分离

## 场景

工具包 Signature Feature 为「导出图水印 stamp」，Monetization Hook 为「解锁自定义 cover/watermark styles」。

## 模式

| 消耗点 | 键 | 逻辑 |
|--------|-----|------|
| 导出保存相册 | `free_remaining_v1`（3）→ 15 coins | 成功 save 后扣 |
| 高级 watermark style | `watermark_unlocked_v1` JSON 数组 | 每 styleId 首次 10 coins；Peach Classic 免费 |

## 实现铁则

- 水印必须在 **WYSIWYG export builder layer**（非 Gal 后处理）
- 导出失败 / capture 失败 → **不扣** free 也不扣 coins
- style unlock 与 export coin 可同屏触发，须 **两次 confirm** 或合并文案明确两项费用

## 案例

Mockoo `功能文档.md` Export / Save Flow + Signature Feature（2026-07-06）

## 导航

[[MOC-iOS-Flutter-开发]] · [[Flutter-widget-rasterize-export]]
