# Teavoo audit-extra-2：Coin Store IAP Layout Canon

- **包**：Teavoo（2026-07-06）
- **检查**：audit-extra-2 `/store` gemstore-layout

## 结论

初检四区布局与 catalog 兜底已齐，购中遮罩缺 `ModalBarrier(dismissible:false)`，已修后 PASS。

## 验收要点

1. **Balance hero**：`SizedBox(height:128)` + 44pt coins FA + 余额数字；`FttezGemStore` 于 `fttez_voyage_leaf`，路由 `/store` 在 `fttez_flux_gate/fttez_app_root.dart` 全屏 push。
2. **Regular 区**：`Regular Packs` + `GridView` 2 列 `childAspectRatio:1.05`，12 SKU Steep00–11。
3. **Promo 区**：`Limited Steeps` + 横滑 `ListView` height 148、卡宽 168；`Stack(clipBehavior: Clip.none)` + `Positioned(top:-6,right:-6)` `-20%` 角标。
4. **Catalog 兜底**：`FttezIapCatalog` Steep00–18；`fttezPriceLabel` 在 `ProductDetails` 缺失时回退静态价；query 失败仍渲染 grid/promo。
5. **购中遮罩**：`Stack` + **`ModalBarrier(dismissible:false)`** + 居中 `CircularProgressIndicator`（勿用可穿透 `Container`+`Card` 代替 barrier）。

## 关联

- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]] §Coin Store / gemstore
- [[2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls]] §ModalBarrier 购买中 loading

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
