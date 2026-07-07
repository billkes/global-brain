# Mockoo audit-extra-2：Coin Store IAP Layout Canon

- **包**：Mockoo（2026-07-06）
- **检查**：audit-extra-2 `/store` gemstore-layout

## 结论

初检 balance hero 无固定高度（渐变卡内容撑高 ≠ 128pt），已修后 PASS。

## 修复要点

1. **Balance hero**：`height: 128` + `primaryContainer` 底；44pt `monetization_on_outlined` + 圆环描边；`labelSmall`「Mockup Coins」+ `displaySmall` 余额数字。
2. **Query 进度**：body 顶 `LinearProgressIndicator(minHeight: 2)` 绑 `sofrpQueryingMo`（视觉蓝图 IAP Canon 补充项）。
3. **四区验收**：hero / Regular `GridView` 2 列 / Promo 横滑 `ListView` + `Stack(clipBehavior: Clip.none)` Deal 角标 / 购买 `ModalBarrier(dismissible: false)`。
4. **Catalog 兜底**：`sofrpPriceLabelMo` 在 `ProductDetails` 缺失时回退 `SofrpIapCatalog` 静态价；Mockup00–18 列表始终渲染；error banner 仅 `queryFailed && !storeAvailable && !querying`。

## 关联

- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]] §Coin Store / gemstore
- [[2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls]] §query 失败仍展示 catalog

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
