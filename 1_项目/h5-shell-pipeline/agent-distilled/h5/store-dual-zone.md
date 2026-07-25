# Store：双区与购买

## Must

- Store 仅当 Screen Inventory 列出时实现；SKU / 币数 / 标价对齐 `iap-catalog.generated.md`。
- UI 分 **Standard** 与 **Promo** 两区（若 catalog 有促销档）；购买走 Bridge `purchase`，全屏 veil 等到 StoreKit 回调。
- 用户取消：静默关 veil；真失败：英文 Retry，余额不变。

## Never

- 硬编码假价或与 catalog 不符的档位。
- App 侧自设购买超时当失败。
- Restore 非消耗 UI（消耗型金币包默认无此流）。

## Check

- 标准区 + 促销区商品与 catalog 分区一致。
- 真机/沙盒：购买成功余额增加；取消无报错弹窗。
