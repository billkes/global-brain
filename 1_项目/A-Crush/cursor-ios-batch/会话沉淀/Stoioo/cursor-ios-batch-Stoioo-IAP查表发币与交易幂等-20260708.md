# Stoioo — IAP 查表发币与交易幂等（2026-07-08）

> 活跃包 · `output/Stoioo-H5/Stoioo/` · `h5_shell` · Bridge B09 `purchase`

## 背景

Coin Store 台账布局完成后做内购逻辑审查：主链路（StoreKit + scroll guard + barrier）可用，但存在 **Dart 信任 H5 传入 coins**、**交易 dedupe 仅内存 Set** 两处与 `功能文档.md` 不一致。

## 审查结论（修复前）

| 项 | 问题 |
|----|------|
| 发币源 | `_rvBuyProductZp` 返回 H5 传的 `coins`，未用 `rv_scene_sku_rv_drift_zp.dart` |
| 幂等 | `_rvSettledTxZp` 重启清空；H5 `res.coinsAdded\|\|grant` 可放大篡改风险 |
| 已 OK | SKU Scene00–18 双端数量一致；`bindStoreGuard`；无 App 超时；取消 `E101` |

## 修复摘要

### Dart

| 文件 | 要点 |
|------|------|
| `rv_bridge_rv_glyph_zp.dart` | `rvFindSceneSkuRvDriftZp(productId)` 决定 `coinsAdded`；忽略 H5 coins 作Grant |
| 同上 | `_rvPurchaseTxKeyZp`：`purchaseID` 优先，fallback verification hash |
| 同上 | 启动 `warmCacheZp` 合并持久 ledger → `_rvSettledTxZp` |
| 同上 | 已结算 tx 返回 `{ coinsAdded: 0, transactionId }` |
| `rv_iap_ledger_rv_drift_zp.dart`（新） | Documents `iap_settled_tx_v1.json` 持久化已处理 transactionId |

### H5

| 文件 | 要点 |
|------|------|
| `rvszp_entry.htm` | `iapFindProduct(pid)` 本地校验；`handlePurchase` 只加 `res.coinsAdded` |
| 同上 | `localStorage iap_settled_tx_v1` 二次防重复入账 |
| 同上 | 取消仅识别 `E101` |

### 与 pitfalls §7 关系

§7 解决 **productId 被 Dart 错误白名单拦截**（Naiioo 模式：H5 传 productId）。Stoioo 保留 H5 商品表展示，但 **发币数量以 Dart SKU  catalog 为准**，H5 `data-coins` 仅作 UI/Bridge 参数，不可作Grant 真相源。见 pitfalls §12。

## 验收

- [ ] Sandbox 购买 Scene00 → +95
- [ ] 取消 → 无 Purchase failed
- [ ] 同一 transactionId 重放 → `coinsAdded: 0`，余额不变
- [ ] Scene06（1490）→ split 解锁

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-CoinStore台账布局与骨架屏组件规范续补-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §7 · §12

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
