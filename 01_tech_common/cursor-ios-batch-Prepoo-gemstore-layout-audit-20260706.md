# Prepoo audit-extra-2：Coin Store IAP Layout Canon

- **包**：Prepoo（2026-07-06）
- **检查**：audit-extra-2 `/store` gemstore-layout

## 结论

初检即 PASS，无需改码。

## 验收要点

1. **Balance hero**：`ErbpvCoinBalanceerpHerobv` 固定 `height:120`、`primaryContainer`、40pt coins icon、`displaySmall` 余额、`labelSmall`「Supply Coins」——对齐视觉蓝图 CoinBalanceHero。
2. **Regular 区**：`headlineSmall`「Regular Packs」+ `GridView` 2 列 `childAspectRatio:1.1`，`ErbpvThinFrameerpCardbv` 卡，`itemCount` 绑 `erbpvRegularerpSkusbv`（Supply00–11，12 SKU）。
3. **Promo 区**：`headlineSmall`「Limited Deals」+ 横滑 `ListView` `height:140`、卡宽 160；`Stack(clipBehavior: Clip.none)` + `Positioned(top:-8,right:-4)` warning 色 `-20%` 胶囊角标。
4. **Catalog**：`ErbpvIaperpCatalogbv` Supply00–18 共 19 SKU；`erbpvPriceLabelForerpSkubv` 在 `ProductDetails` 缺失时回退静态 `priceLabel`。
5. **非 ListTile 商城**：商品区为 Grid + 横滑卡；Settings 页 ListTile 不计入 store 布局。
6. **IAP 配套**：顶 `LinearProgressIndicator(minHeight:2)`；购中 `ModalBarrier` + 居中 spinner（audit-7 已验）。

## 关联

- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]] §Coin Store / gemstore
- [[2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls]] §query 失败仍展示 catalog

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Prepoo]]
