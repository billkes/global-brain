# h5_shell IAP grant-then-finish 丢币防护 pitfalls

> h5_shell（Flutter / Swift / OC 任一 runtime）内购的**跨包共性**：金币账本在 H5、交易 `finish` 在壳，二者靠 bridge「隔空传话」。若加币与 `finish` 耦合、或 `finish` 早于 H5 落库、或后台监听只 finish 不回传，会**付款成功不到币 / 偶发重复加币**。Reviio-Swift 全链路审计沉淀（2026-07-20），已回写流水线规范 `docs/H5壳IAP协议.md §5`。

## 核心结论（所有 runtime 必读）

**加币与 finish 必须解耦，用 grant-then-finish 握手 + txnId 幂等闭环。**

```
壳 purchase()/监听 → 验签 → 记入「待 finish」表 + 推 grant（【不】finish）
H5 收到 grant → 按 txnId 幂等加币 + 持久化 → 调 finishTransaction(txnId)
壳 收到 ack → 才 transaction.finish() / completePurchase
```

## 丢币三宗罪（禁止复现）

| # | 现象 | 根因 | 修复 |
|---|------|------|------|
| 1 | 中断购买后币永久丢失 | 后台交易监听（`Transaction.updates` / `purchaseStream`）只 `finish` 不回传 H5；消耗型 finish 后不再重投 | 监听器改为 `report()` 推 grant，由 H5 加币后再 finish |
| 2 | 回调丢/App 被杀 → 付款成功没币 | `finish` 早于 H5 落库（先 finish 再回传 H5 加币） | **先发放后 finish**：finish 延到 H5 `finishTransaction` ack 之后 |
| 3 | restore 兜底失效 | 直接购买/监听都立即 finish → `Transaction.unfinished` 恒空，消耗型 restore 永远「Nothing」 | 不再 auto-finish；未 ack 的交易保持 unfinished，下次启动经监听重投自愈 |

## 强制规则

| 规则 | 要点 |
|------|------|
| **单一加币路径** | 只经 grant 事件；壳**不**在 `purchase` 应答里结账、不回传余额让 H5 覆盖 |
| **txnId 幂等** | H5 持久化「已加币 txnId 集合」，重复投递只补 `finishTransaction`、不再加币；账本记 txnId。禁纯 `balance += coins` |
| **启动即监听** | 壳在 App 启动（非进商店）就注册交易监听，接住启动补发的中断/Ask to Buy/跨设备交易 |
| **pending 非失败** | Ask to Buy/SCA 待验证 → 提示「待批准，通过后自动到账」，不弹失败；批准后经监听补发 |
| **bridge 层禁前端超时** | `purchase`/`restore` 不设任何 App/H5 侧超时（Timer/.timeout/Watchdog/任意兜底秒数）；仅 Store 终态解除。用户输密码久也不得判超时 |
| **推送时序不丢事件** | grant 可能在 H5 首帧前产生：壳缓冲到 `shellReady` 再 flush；H5 订阅前的 grant 也排队待订阅冲刷 |
| **支付 UI 锁定** | 支付中全屏不可穿透遮罩、全部按钮 disabled、拦返回；仅终态解除 |

## Bridge 能力增量（登记到《H5-Bridge协议》）

| 能力 | 方向 | 说明 |
|------|------|------|
| `finishTransaction {txnId}` | H5→壳 | H5 币落库后回执，壳据此 finish；已 finish 幂等 no-op |
| `grant {productId,coins,txnId}` | 壳→H5 | 主动推送（不占 callbackId），验签后、finish 前发出 |

## 自测

- 购买中杀 App → 重启**自动补币且不重复**
- 系统支付页久留输密码 → **不超时**、成功后到账
- restore/跨设备/Ask to Buy 批准 → 都能经 grant 通道到账一次

## 关联

- 规范落点：`cursor-ios-batch/docs/H5壳IAP协议.md §5`、`docs/H5壳Flutter交付自检清单.md §4`
- Flutter 单栈内购踩坑（页面 loading/取消/超时）：[[2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls]]
- 内购页版式与「禁 App 侧超时」总则：各包 `ios-iap-page-schemes.md`（源 `docs/内购页方案.md`）

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
