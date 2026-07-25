# Paiooi 内购页差异化重构 + 美化 + 逻辑自检（2026-07-06）

## 任务

`/hukess-start`：内购页做差异化重构处理、美化、最后检查逻辑。

## 结论

`piaii_coin_store_layer.dart` 按阅读角/甲醛 gauge 主题完成 UI 差异化；购买与 query 链路未改；`audit_iap_loading.py` PASS。

## 差异化布局

| 区块 | 叙事 | 版式 |
|------|------|------|
| 页标题 | Calm Coin Vault | 居中 AppBar |
| 余额 | Vault balance 英雄卡 | 青渐变 + gauge 水印 + 钱包圆环 |
| 非促销 | Allowance Ledger | **双列网格** stamp 卡 + 渐变价 + Top up |
| 促销 | Nook Rush Tickets | **横滑票券** + `-XX%` 角标（`Clip.none`）+ Claim ticket |
| 合规 | consumable / Apple caption | 圆角 footnote 条 |

两专区版式互异（网格 vs 横滑），符合 `ios-iap-page-schemes.md` §强制固定规则。

## 改动文件

- `lib/.../piaii_coin_store_layer.dart` — 主 UI 重构
- `lib/.../piaii_shared_glyphs.dart` — `PiaiiPurchaseiiOverlay` 加 Semantics「Processing purchase…」

未改：`piaii_iap_catalog.dart`、`piaii_token_mesh_gate.dart`（Presenter 逻辑保持）。

## 逻辑自检清单

| 项 | 状态 |
|----|------|
| 进页懒 init IAP + listen | ✅ |
| query：`LinearProgressIndicator`，catalog 始终可见 | ✅ 新增 |
| 错误条：`queryFailed && !storeAvailable && !querying` | ✅ |
| 价格：StoreKit 空串 → catalog 静态价 | ✅ |
| 支付锁：`purchaseInProgress` 禁 Buy/刷新/返回 | ✅ |
| `PopScope(canPop: !locked)` 拦截系统返回 | ✅ 新增 |
| 遮罩：`ModalBarrier` + spinner，无 `await showDialog` | ✅ |
| 禁止 `Timer` / `.timeout()` | ✅ |
| `finally` 清 querying | ✅（既有） |
| cancel/error → `piaiiFinishiiPurchaseCycle()` | ✅（既有） |
| `audit_iap_loading.py` | PASS |

## 主题化要点（Paiooi 单包）

- 霓虹午夜青 `ColorScheme.primary` 保留；分区叙事绑定 Nook / Vault / Gauge。
- 非促销用 `PiaiiPrimaryiiButton` 替代裸 `FilledButton`，与全 app 渐变按钮一致。
- 促销折扣从 `originalLabel` / `priceLabel` 解析百分比，角标 `Stack(clipBehavior: Clip.none)` 防裁切。

## 未提纯至 2_领域

本次为单包 UI 主题化，共性已覆盖于 [[2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls]] §Coin Store 美化验收；无新增跨项目陷阱。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Paiooi/cursor-ios-batch-Paiooi-iap-loading-20260704]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
