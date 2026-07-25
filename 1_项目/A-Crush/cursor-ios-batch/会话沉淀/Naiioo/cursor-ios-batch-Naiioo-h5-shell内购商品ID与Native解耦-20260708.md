# Naiioo · h5_shell 内购商品 ID 与 Native 解耦

> 日期：2026-07-08  
> 包：`Naiioo-H5` · `h5_shell`  
> 工作区：`output/Naiioo-H5/Naiioo/`

## 背景

用户将 H5 非促销列表首项商品 ID 改为 `311400` 做沙箱测试，点击购买仍失败（有 loading、无 Apple 支付页、提示 Purchase failed）。

## 根因

| 层 | 问题 |
|----|------|
| H5 | `IAP_REGULAR[0].id` 已改为 `311400`，`bridgeCall('purchase', { productId })` 正常发出 |
| Dart | `_maniczsCatalog` 白名单仍为 `Manic00`，`firstWhere` 在 StoreKit 之前抛 `INVALID_ARGUMENT / Unknown productId` |
| 架构误解 | 误以为改 H5 商品 ID 须同步改 Dart catalog；本包业务在 H5，Native 不应维护商品表 |

补充：H5 商品列表为静态 `IAP_REGULAR` / `IAP_PROMO`，**不会**从 App Store 拉价；改 ID 后 UI 仍显示 95 coins / $0.95 属正常。实际加载脚本为 `zsnar_entry.htm` → `zsnar_core.js`（非 `zsnar_render.js`）。

## 修复

### Dart — 薄 Bridge，不维护 catalog

文件：`lib/zsnar_naiioo/zsnar_core/zsnar_ring_strip/zsnar_nova_unit_anchor.dart`

- 删除 `ZsnarManiczsSku`、`_maniczsCatalog`、`_coinzsBalance`
- `purchase` 仅校验 `productId` + `coins`（H5 传入），直接 `queryProductDetails` → `buyConsumable`
- 成功返回 `{ productId, coinsAdded }`；余额由 H5 `localStorage`（`coin_balance_v1`）管理

### H5 — 购买时携带 coins

文件：`assets/zsnar_vault/zsnar_panels/zsnar_core.js`（`zsnar_render.js` 同步）

- 商品 tile 增加 `data-coins`
- `handlePurchase` 读取 `data-coins`，`bridgeCall('purchase', { productId, coins })`

## 购买链路（修复后）

```
H5 点击 tile
  → bridgeCall('purchase', { productId, coins })
  → Dart _buyzsProduct（无 catalog 白名单）
  → StoreKit queryProductDetails(productId)
  → buyConsumable → purchaseStream 终态
  → resolve { coinsAdded } → H5 更新 store.coinBalance
```

## 测试注意

| 错误码 | 含义 |
|--------|------|
| `INVALID_ARGUMENT / coins is required` | tile 缺 `data-coins` 或未传 coins |
| `NOT_FOUND / Product not found in store` | Connect / 沙箱无该 productId（如 `311400` 未配置） |
| `FAILED_PRECONDITION / IAP unavailable` | StoreKit 未就绪，启动后稍等再试 |

`Runner.xcscheme` 未绑本地 `.storekit`，走真机沙箱 / Connect。

## 约束（本包）

- **商品 ID、coins、价格展示**：H5 `IAP_REGULAR` / `IAP_PROMO` 为唯一业务源
- **Dart**：只做 StoreKit 通道，禁止再维护 `Manic00–18` 类白名单
- **Connect**：测试用 ID（如 `311400`）须在 App Store Connect 存在且与 Bundle ID 匹配

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §7
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
