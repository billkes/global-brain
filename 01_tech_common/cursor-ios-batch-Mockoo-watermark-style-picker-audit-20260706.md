# Mockoo 水印样式选择器 10-coin 解锁门

## 场景

audit-extra-6：Watermark Style Picker Apply — 高级样式不在 `watermark_unlocked_v1` 时需 10-coin 确认；余额不足跳转 Coin Store；成功才扣币并持久化 styleId；Peach Classic 永不扣币；解锁冷启保留。

## 根因

`sofrpWatermarkPickerMo` Apply 直接 `sofrpSetActiveStyleMo`，绕过 `sofrpTryUnlockStyleMo` / `SofrpDialogGateWave` 门控。

## 修复模式

1. `peach_classic` 或已在 `sofrpUnlockedStylesMo` → 仅设 `active_watermark_style_v1`
2. 否则：`sofrpCoinConfirmMo(10)` → `sofrpCanSpendMo(10)` 失败则 `sofrpInsufficientCoinsMo`（Open Store → `/store`）→ `sofrpTryUnlockStyleMo`（vault 内 `sofrpSpendCoinsMo` + `watermark_unlocked_v1` JSON）→ `sofrpHydrateMo` → `sofrpSetActiveStyleMo`

## 勿

- Apply 前不 confirm 就调用 `sofrpUnlockStyleMo`（用户取消也会扣币风险）
- 把 export 15-coin 与 style 10-coin 合并为单次扣费（功能文档要求可同屏两次 confirm）

## 导航

[[cursor-ios-batch-watermark-export-gating-split-20260706]] · [[MOC-iOS-Flutter-开发]]
