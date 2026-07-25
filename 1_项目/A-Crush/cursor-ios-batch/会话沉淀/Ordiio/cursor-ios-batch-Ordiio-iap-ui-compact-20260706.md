# Ordiio 内购页美化 + 尺寸收紧

> 日期：2026-07-06  
> 工作区：`output/Ordiio-Flutter/Ordiio/`  
> 批次：`task.csv` 在列（活跃包）

## 会话摘要

1. **内购页主题化重构**（`maora_coin_store_layer.dart`）：Closet 叙事差异化 — Shelf Packs 2 列网格 + Limited Closet Sale 横向票券；渐变余额 Hero、Duotone icon、渐变购买 pill、玻璃支付遮罩。
2. **IAP 逻辑补全**（`maora_purchase_service.dart`）：无 SKU SnackBar、成功/duplicate 反馈、真失败 AlertDialog、`PopScope` 支付中拦截；禁止 Timer/timeout。
3. **视觉精修**：AppBar 副标题、票券穿孔 + 折扣 chip、Best Value 角标、`maoraWarning` token（`maora_theme_config.dart`）。
4. **尺寸收紧**（用户截图反馈中间空白过大）：去掉卡片内 `Spacer()`；固定 cell 高度 **118pt** + 屏宽动态 `aspectRatio`；Hero / 促销轨 / 分区间距同步压缩。

## 改动文件

| 文件 | 变更 |
|------|------|
| `lib/.../maora_spark_slot/maora_bay/maora_coin_store_layer.dart` | 全量 UI：双专区、Hero、渐变 buy pill、紧凑网格与票券 |
| `lib/.../maora_byte_port/maora_bay/maora_purchase_service.dart` | 购买反馈、PopScope 配合、无 SKU 前置校验 |
| `lib/.../maora_shell/maora_theme_config.dart` | `MaoraThemeConfig.maoraWarning()` |

## 布局要点（紧凑化）

| 项 | 修复前 | 修复后 |
|----|--------|--------|
| 常规卡 | `childAspectRatio: 0.76` + `Spacer()` | 固定高 118pt、动态 ratio、`Align` 顶对齐、间距 8pt |
| 促销轨 | 高 204pt + `Spacer()` | 高 158pt、宽 252pt、无 Spacer |
| Hero | `displayLarge` + 大 watermark | `titleLarge`、水印 88pt 置底角 |

## 合规自检

- 非促销 / 促销两专区、布局形态不同 ✅
- 非促销无原价；促销有删除线 + 角标 ✅
- 无 `Timer` / `.timeout()` ✅
- 支付 ModalBarrier 不可 dismiss ✅

## 验证

```bash
flutter analyze lib/.../maora_coin_store_layer.dart lib/.../maora_purchase_service.dart  # 0 issues
```

## 手测清单

- [ ] 常规卡中间无大块空白（375pt 模拟器）
- [ ] 促销横滑完整、角标不被裁切（`clipBehavior: Clip.none`）
- [ ] 无 SKU 点 Buy → SnackBar 无 loading 闪
- [ ] 支付中边缘返回 → 拦截 + SnackBar

## 关联规范

- `Ordiio/ios-iap-page-schemes.md`
- `Ordiio/视觉蓝图.md` §17 Coin Store
- `Ordiio/iap-catalog.generated.md`（00Closet–18Closet）
- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]] §IAP 网格 Spacer 空白
- [[2_领域/App-Store-审核风控/a面研发checklist/07-Flutter内购loading/SKILL]]

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 批次 MOC：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
