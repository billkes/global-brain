# Flutter IAP / StoreKit 踩坑

> 内购页行为与依赖版本。与 A 面 #07 内购 loading checklist 互补。

## StoreKit 查询失败仍展示本地 catalog

| 项 | 说明 |
|----|------|
| **现象** | 模拟器或未配 App Store Connect 时内购页无商品 |
| **根因** | 仅依赖 `queryProductDetails` 结果渲染列表 |
| **修复** | query 失败 / `notFoundIDs` 非空时仍渲染本地 `IapProduct` catalog；StoreKit 价格可 overlay，不阻塞列表 |
| **适用** | 工具包批次（见 `工具包Flutter产品要求.md`）；Annioo / Nibioy 等四包已修 |

## Row 内 ElevatedButton 无限宽度

| 项 | 说明 |
|----|------|
| **现象** | IAP 商品行内 Buy 按钮报 `BoxConstraints forces an infinite width` 或布局溢出 |
| **根因** | `Row` 子级 `ElevatedButton` 默认 `minimumSize` 含 `width: 64`，在横向 unbounded 约束下撑满 |
| **修复** | `ElevatedButton.styleFrom(minimumSize: const Size(0, 48))`（高度保留，宽度不限） |
| **适用** | 内购页商品 `Row` + 右侧购买按钮（Annioo 批次） |

## 购买中 loading（ModalBarrier）

| 项 | 说明 |
|----|------|
| **现象** | 点 Buy 后用户仍可重复点击；或 cancel 后遮罩不消失 |
| **根因** | 无全屏 phase 遮罩；`purchaseInProgress` 未驱动 UI |
| **修复** | `Stack` + **`ModalBarrier`** + `CircularProgressIndicator`；`purchaseInProgress` false 或 catch 取消后移除 |
| **适用** | 所有内购页 |

## GetX：purchaseInProgress 必须用 Obx

| 项 | 说明 |
|----|------|
| **现象** | 用户取消 Apple 支付或 duplicate 后，Buy 按钮仍 disabled；刷新仍可点 |
| **根因** | GetX `RxBool` 在 `build()` 里直读 `.value`，**未包 `Obx`**，状态变 UI 不 rebuild |
| **修复** | 商品列表 / 刷新按钮用 **`Obx(() => … _iap.purchaseInProgress.value …)`**；支付中 `onPressed: null` |
| **适用** | GETX 批次内购页（Passoo `WnpauWnCoinStoreLayer`，2026-06-30） |

## 禁止 App 侧 StoreKit 超时（Future.timeout / Timer）

| 项 | 说明 |
|----|------|
| **现象** | 真机支付慢或 Ask to Buy 时，2s 后 loader 消失、按钮恢复，但 Store 交易仍在进行 → 重复下单 / 到账丢失风险 |
| **根因** | Agent 为满足「loading 不能卡死」给 `queryProductDetails` / `buyConsumable` 加 **`.timeout()`** |
| **修复** | **删除**全部 `Timer`、`Future.timeout`、Watchdog；query 用 `try/catch/finally`；支付 loading **只等 `purchaseStream` 终态** |
| **自检** | 内购 Dart 文件搜索：`.timeout(`、`Timer(`、`took too long` — 出现即违规 |
| **规范** | 各包 `ios-iap-page-schemes.md`；A 面 #07 SKILL |
| **案例** | Passoo `WnpauWnPurchaseHelperPresenter.buyProductwn` 曾 `.timeout(2s)`，已移除（`a1c5b5a`） |

## storekit2_purchase_cancelled

| 项 | 说明 |
|----|------|
| **现象** | 用户取消 Apple 支付 → `Unhandled Exception: storekit2_purchase_cancelled` |
| **根因** | StoreKit 2 取消走异常路径 |
| **修复** | `buyConsumable` 外层 catch；静默 `_finishPurchaseCycle` + `hideLoader`；**勿**当错误弹 Toast |
| **适用** | `in_app_purchase` + iOS StoreKit 2 |

## font_awesome_flutter / Color.withValues

| 项 | 说明 |
|----|------|
| **现象** | analyze 报 `Color.withValues` 未定义 |
| **根因** | `font_awesome_flutter` 10.9+ 或业务代码用了 Flutter 3.27+ API，当前 SDK 较旧 |
| **修复** | 依赖侧锁定 **`font_awesome_flutter: 10.4.0`**；**业务代码**用 **`withOpacity(alpha)`** 替代 `withValues(alpha: …)` |
| **适用** | 内购页 FontAwesome 图标 + 全项目 Color 透明度写法（Annioo 等旧 SDK 批次） |

## 关联

- A 面 #07：`02_audit_risk/a面研发checklist/07-Flutter内购loading/SKILL.md`
- B 面内购监听：`02_audit_risk/b面合并checklist/11-内购监听/SKILL.md`
