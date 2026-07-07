# Mockoo Programmer 实现沉淀

> 日期：2026-07-06 · 包：`Mockoo-Flutter/Mockoo`

## 结论

1. **骨架 → 可运行**：原实现 `SofrpWaveHub` 内存假数据 + `CoinManager` 空 stub；补齐 `SofrpVaultInteractor`（SharedPreferences 全实体键）+ `SofrpCoinManager`（`in_app_purchase` 19 SKU Mockup00–18）+ 路由 `_sofrpWrapMo` 内 `sofrpHydrateBlocsMo`。
2. **IAP 促销区过滤**：勿 `id.contains('Mockup1')`（会含 Mockup10–18）；拆 `sofrpRegularMo` / `sofrpPromoMo` 常量表；query 错误条条件 `queryFailed && !storeAvailable && !querying`。
3. **Legal WebView**：`webview_flutter_wkwebview: 3.17.0` override + `await setOnHttpAuthRequest` + `addPostFrameCallback` 后 `loadRequest`。
4. **导出**：单 `RepaintBoundary` builder 340×425（1080:1350）；`gal` 成功后再扣 `free_remaining_v1` / 15 coins；`SofrpWalletBloc` 刷新。
5. **资产**：运行时路径 `assets/sofrp/panels|icons/`（`SofrpAssetLane`）；`本包维度锁.json` slot 路径为 Phase3 占位，pubspec 仅声明 sofrp 根。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
- [[2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls]]
- [[2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls]]
