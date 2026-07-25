# Nailoo — Folio 详情 / Bloom 列表 / GemStore UI 与 IAP 逻辑审查

> 日期：2026-07-06  
> 工程：`output/Nailoo-Flutter/Nailoo`  
> 批次：活跃（`task.csv` B01027）

## 摘要

单次会话完成 Shade/Bloom folio 页 UI 精修、GemStore 内购页美化，并对 IAP 购买链路做规范对照审查与关键逻辑修复。

## 变更清单

### 1. Folio Entry Detail（`nauji_entry_uj_detail.dart`）

- 新增 risograph 叠印卡片、分区卡片（Product Note / Inspiration / Salon Memo / Timeline）
- 照片 Hero 使用 export prep 装饰框 + meta 条（风格、日期、季节）
- 共用组件落盘：`NaujiRisoujStackCard`、`NaujiArticleujSection`、`NaujiBleedujDivider`、`NaujiRisoujStripeujBand`（`nauji_shared_uj_widgets.dart`）

### 2. GemStore 内购页（`nauji_gem_uj_store.dart`）

- 余额 Hero：`AnimatedSwitcher` + risograph 色带 + Free exports 读数
- Standard 2 列网格 + Promo 横滑，**专区顺序调整为 Standard → Promo**（符合 `ios-iap-page-schemes.md`）
- 查询中 `LinearProgressIndicator`；失败 Retry 卡片
- 支付中 `PopScope` + 返回键拦截

### 3. Shade Browse 按钮（`nauji_shade_uj_tab.dart`）

- **根因**：`Browse Styles` 绑定 `_naujiSwitchujTab(0)`，已在 Shade 页时无效果
- **修复**：`Scrollable.ensureVisible` 滚至 chip 行 + SnackBar 提示

### 4. Bloom 列表 / 页面（`nauji_bloom_uj_tab.dart`）

- 按风格分组 risograph 卡片，行间 divider 替代独立边框
- 统计条、筛选区卡片化、分区色带标题、底部 Open Shade 引导

### 5. IAP 逻辑审查与修复（`nauji_folio_uj_store.dart` · `NaujiPurchaseujLane`）

| 问题 | 修复 |
|------|------|
| `naujiShowujQueryError` 要求 `!storeAvailable`，Store 可用但 query 失败时不显示 Retry | 改为仅 `queryFailed && !inProgress` |
| 无 `ProductDetails` 点击购买静默失败 | SnackBar 提示 |
| 支付成功/失败无用户反馈 | 成功/失败 SnackBar |
| 支付中可 pop 商店 | PopScope + 返回拦截 |
| `buyConsumable` 未显式 `autoConsume: true` | 已补 |
| `dispose` 支付中 cancel stream | 支付进行中不 cancel |

## 合规核对（IAP）

- ✅ 延迟 init（仅 GemStore 进入）
- ✅ 无 Timer / `.timeout()` / Watchdog
- ✅ 19 SKU `00Polish`–`18Polish` 与 `iap-catalog.generated.md` 一致
- ✅ 全屏 Processing 遮罩、防连点、pending 保持锁定、`completePurchase`、tx 去重
- ✅ iOS 工程无 `.storekit` Scheme 绑定
- ⚠️ 真机需验证 Connect SKU 与 Bundle ID 对齐

## 关键文件

```
lib/nauji_nailoo/nauji_drift_lane/nauji_drift_lane_leaf/
  nauji_entry_uj_detail.dart
  nauji_bloom_uj_tab.dart
  nauji_shade_uj_tab.dart
  nauji_gem_uj_store.dart
lib/nauji_nailoo/nauji_nova_slot/nauji_nova_slot_leaf/
  nauji_folio_uj_store.dart
lib/nauji_nailoo/nauji_shell_uj_lane/
  nauji_shared_uj_widgets.dart
```

## 待验

- [ ] 沙箱：购买成功到账、取消、SKU 缺失 Retry 后购买
- [ ] Shade 空态 Browse Styles → chip 可见 + SnackBar
- [ ] Bloom 短列表滚动到底部引导卡片

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
