# IAP Catalog 与 Free Tier

## Must

- 商品表以包内 `iap-catalog.generated.md`（及登记入口商品码）为唯一真相；规格与 Store UI **不得发明 SKU / 价格**。
- `功能文档.md` 须含 **IAP Catalog & Free Tier**：免费导出次数起点、耗尽后单次导出金币成本、消耗型（无非消耗解锁 UI）。
- Store 路由仅当 Screen Inventory 列出时 MUST；购买走 Bridge `purchase`，成功后本地钱包入账。

## Never

- 硬编码假价 / 假 `productId` / 与 catalog 不一致的档位表。
- 把「可恢复非消耗」写进规格却无登记与壳侧策略。
- 免费额度用尽后静默失败、无 Store 引导或无金币门槛文案。

## Check

- 规格中的 productId / 币数 / 标价与 `iap-catalog.generated.md` 逐行可对上。
- Free tier 数字与 BR（或等价规则）一致，且实现侧可测。
