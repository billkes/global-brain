# Flutter IAP / StoreKit 踩坑

> 内购页行为与依赖版本。与 A 面 #07 内购 loading checklist 互补。

## StoreKit 查询失败仍展示本地 catalog

| 项 | 说明 |
|----|------|
| **现象** | 模拟器或未配 App Store Connect 时内购页无商品 |
| **根因** | 仅依赖 `queryProductDetails` 结果渲染列表 |
| **修复** | query 失败 / `notFoundIDs` 非空时仍渲染本地 `IapProduct` catalog；StoreKit 价格可 overlay，不阻塞列表 |
| **适用** | 工具包批次（见 `工具包Flutter产品要求.md`）；Annioo / Nibioy 等四包已修 |

## query 失败 error banner 误报（catalog 已展示）

| 项 | 说明 |
|----|------|
| **现象** | 模拟器上商品列表与 catalog 价正常，顶部仍显示 **Could not load products** + Reload |
| **根因** | UI 条件写 **`queryFailed && productDetails.isEmpty`** 或 **`response.error != null`**；StoreKit 空结果时 `queryFailed=true` 但本地 catalog 仍可渲染 |
| **修复** | 错误条仅当 **Store 不可用**：`queryFailed && !storeAvailable && !querying`；catalog 兜底价由 `faponPriceLabel` 回退静态 label，**不阻塞列表** |
| **勿** | query 失败就全页 error 态隐藏 Regular/Promo 区 |
| **案例** | Runioy `fapon_velm_coin_store_layer.dart` `_faponShowQueryError`（2026-07-02）；沉淀 `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-UI精修.md` |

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
| **现象** | 点 Buy 后用户仍可重复点击；或 cancel 后遮罩不消失；或 **整页卡死、spinner 不转** |
| **根因** | 无全屏 phase 遮罩；`purchaseInProgress` 未驱动 UI；**或 `uyShowLoader` 内 `await showDialog` 阻塞 `buyConsumable`**（dialog 须 pop 才返回，而 pop 依赖 purchase 终态 → 死锁） |
| **修复** | `Stack` + **`ModalBarrier`** + `CircularProgressIndicator`；`purchaseInProgress` false 或 catch 取消后移除；**若用 showDialog：`showDialog(...)` 勿 await**，仅 `await endOfFrame` 后调 `buyConsumable` |
| **适用** | 所有内购页 |
| **案例** | Inkloo `uy_coin_store_view_pj.dart`（2026-07-02） |

## 进页 init / query 状态变更误 pop 内购页（Navigator.pop 关错层）

| 项 | 说明 |
|----|------|
| **现象** | 点 Coin Store **闪进闪退**；第二次点无反应或导航异常 |
| **根因** | `onStateChanged` 里为关购买 loader 写 `_tryPopLoader()`，条件用 **`!buying && !purchaseLoaderShown`**（或 service 侧 `_uyPurchaseLoaderShownPj == false`）。**进页 query 初始化**时 buying/loader 均为 false → `Navigator.canPop()` 为真 → **pop 掉 Coin Store 路由本身**（loader 未开时也执行 pop） |
| **修复** | View 侧维护 **`_loaderVisiblePj`**（或等价）：仅在 **`showDialog` / showLoader 前设 true**；`_tryPopLoader` **先判 `_loaderVisible`**，pop 成功后置 false；**勿**用 service 的 `purchaseLoaderShown==false` 单独触发 pop |
| **勿** | `if (canPop()) pop()` 无 guard — 会把 push 进来的内购页当 loader 关掉 |
| **测试** | push 进 Store → `pump(500ms×2)` → 仍 **`find.text('Coin Store')`**；见 `test/pages/coin_store_test.dart` §stays open after IAP init |
| **案例** | Inkloo `uy_coin_store_view_pj.dart`（2026-07-02 对话批次） |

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
| **根因** | StoreKit 2 取消走异常路径（`buyConsumable` await 抛出，不一定先到 `purchaseStream`） |
| **修复** | `buyConsumable` 外层 `on PlatformException catch`；识别 `code == storekit2_purchase_cancelled` 或 message 含 cancel；调用统一 **`vnFinishPurchaseCycleAr()`**（或 `_finishPurchaseFlow`）复位 `purchaseInProgress` + `notifyListeners`；**勿** AlertDialog / 错误 Toast |
| **stream 侧** | `PurchaseStatus.error` 且 error.message 含 cancel、`PurchaseStatus.canceled` 同样走 finish + **`completePurchase`**（`pendingCompletePurchase` 时） |
| **duplicate** | message 含 `duplicate_product` / `storekit_duplicate` → 静默 finish，勿当失败弹窗 |
| **适用** | `in_app_purchase` + iOS StoreKit 2 |
| **Provider 参考** | Treloo `VnIapLaneAr.vnIsPurchaseCancelAr` / `vnFinishPurchaseCycleAr` / `vnCompletePurchaseIfNeededAr`（`vn_iap_lane_ar.dart`，2026-07-01） |
| **测试** | `test/a_side/iap_cancel_test.dart` — 取消识别 + finish cycle；需 `trelooTestInit()` 初始化 binding |

## font_awesome_flutter / Color.withValues

| 项 | 说明 |
|----|------|
| **现象** | analyze 报 `Color.withValues` 未定义 |
| **根因** | `font_awesome_flutter` 10.9+ 或业务代码用了 Flutter 3.27+ API，当前 SDK 较旧 |
| **修复** | 依赖侧锁定 **`font_awesome_flutter: 10.4.0`**；**业务代码**用 **`withOpacity(alpha)`** 替代 `withValues(alpha: …)` |
| **适用** | 内购页 FontAwesome 图标 + 全项目 Color 透明度写法（Annioo 等旧 SDK 批次） |

## 沙盒测 SKU：Dart 硬编码 catalog（勿 runtime 读 JSON / 勿 index 拼 ID）

| 项 | 说明 |
|----|------|
| **需求** | 开发/沙盒阶段要**随手改 productId** 对齐 App Store Connect 或 StoreKit Configuration，不想改 JSON、不想 `Steep`+index 自动生成 |
| **反模式 1** | `risedProductIdFor(index)` / `base + pad(index)` — 改 ID 须动代码逻辑，易与 ASC 单档不一致 |
| **反模式 2** | `rootBundle.loadString('assets/iap-products.json')` — 改 ID 要动 assets + 有时须 full restart；与「单文件改字符串」诉求不符 |
| **推荐** | 独立 **`lib/**/rised_iap_catalog.dart`**（或各包 `*IapCatalog*` / `*country_preset_gate*`）：`static const List<…> risedRegularProducts / risedPromoProducts`，每档 **`risedProductId` 字面量** + coins + 兜底价 label |
| **Presenter** | init 时 **`List.from(catalog)`** 赋给 presenter 列表；**`_risedAllConfiguredProductIds()`** 仍从列表收集 ID 去 `queryProductDetails`；购买 fulfillment 仍按 ID 查 coins |
| **pubspec** | **不要**再注册 `assets/iap-products.json`（App 不读则不必打进包） |
| **文档/批次** | 根目录 `iap-products.json` + `iap-catalog.generated.md` 仍可保留给 batch / ASC 验收对照；**上架前**须把 Dart catalog 的 20 档 ID 与 ASC **逐字一致** |
| **案例** | **Steepo**（87-0630）：`lib/rised_steepo/rised_helper/rised_iap_catalog.dart` + `rised_gem_store_presenter.dart` 同步加载；Passoo 同类：`wnpau_wn_country_preset_gate.dart` 硬编码，测试期首档可暂 `311400` |
| **改 ID 流程** | 1) 改 catalog 里对应 `risedProductId` → 2) ASC / `.storekit` 建同 ID → 3) **热重启** → 4) 点 Buy 验证 query 非空 |

## Provider / ChangeNotifier 批次：购买态 UI 联动

| 项 | 说明 |
|----|------|
| **现象** | 支付中仍可点返回 / 刷新 / 其他档位 Buy |
| **根因** | 仅 overlay 显隐绑 `purchaseInProgress`，列表按钮与 AppBar **未读同一 flag** |
| **修复** | `Consumer`/`vnLockedAr = purchaseInProgress` → 返回 `onPressed: null`、刷新 disabled、各卡 `vnEnabledAr: !locked`；overlay 与按钮同帧 rebuild |
| **与 GetX 对照** | Passoo 用 **`Obx`**；Provider 批次用 **`notifyListeners` + Consumer**，语义等价 |
| **案例** | Treloo `vn_coin_store_ar.dart`（2026-07-01）；**Treloo `vn_iap_lane_ar.dart` cancel catch**（2026-07-01） |

## Coin Store 美化验收（工具包 §8 对齐）

| 块 | 最低要求 |
|----|----------|
| Balance | 渐变 + 大数字 + 刷新 |
| Regular | 自定义卡（非裸 ListTile）；价格渐变按钮 |
| Promo | 与 Regular **分区**；角标 + 划线原价；横向滚动 |
| 合规 | 底部 consumable / Apple 处理 caption |
| **禁止** | App 侧 `Timer` / `.timeout()` 结束支付 loading（见上文） |
| **主题化** | 勿三包同型：按视觉锁改分区叙事/图标（例 Braoio 厨房 Pantry Jar + Market Ticket；**Inkloo** Regular 账本 + Promo 横滑大卡，见 `Flutter-ui-layout-pitfalls.md` §Inkloo Coin Store；**Fanioo** navy+gold 双区，见 `_sessions/Fanioo/iap-compose-ui-polish`） |

## 导出免费池 `free_remaining_v1` = 3（87-0703 六包 + Paiooi）

| 项 | 说明 |
|----|------|
| **现象** | 各包 export gate 不一致；gal 成功前已扣费 |
| **根因** | PM deck `monetizationHook` 统一；无共享 prefs 键 |
| **修复** | prefs **`free_remaining_v1` default 3**；第 4 次 Confirm/coins；**gal 成功后再 dispatch/charge**；save 失败 restore |
| **案例** | Bakioo · Nailoo · Ordiio · Swaioo · Wardio · Skinoo · Paiooi export-countdown（2026-07-03–04） |

## Redux dispatch 与 audit_iap_loading 误 PASS（Paiooi）

| 项 | 说明 |
|----|------|
| **现象** | `audit_iap_loading.py` 报告 PASS，但购买中仍可点返回 |
| **根因** | Redux 用 `dispatch(piaiiQueryingii: true)`；脚本正则只匹配 `_querying = true` 赋值写法 |
| **修复** | 人工仍查 **`finally { dispatch querying:false }`** + `ModalBarrier` overlay；勿仅靠 audit 脚本 |
| **案例** | Paiooi `iap-loading-20260704`（2026-07-04） |

## Partial query 两策略（禁用 Buy vs 点击前 SnackBar）

| 项 | 说明 |
|----|------|
| **现象** | Store 可用但部分 SKU 无 `ProductDetails`；模拟器全灰或点 Buy 行为不一致 |
| **根因** | `notFoundIDs` / query 部分失败时，Buy 策略未与 UX 对齐 |
| **修复** | **策略 A**：partial hint + **`isProductPurchasable` 禁用 Buy**；**策略 B**：不禁用 UI，**点击前** `containsKey` 检查，缺 SKU 才 SnackBar「refresh」；**取消购买勿**把 `buy()` 返回 false 当 SKU 不可用 |
| **案例** | Bakioo `coin-store-iap-audit` · Wardio `coin-store-polish` / `hukess-coin-store-session`（2026-07-03） |

## IAP query loading 勿与「catalog 未 loaded」混绑

| 项 | 说明 |
|----|------|
| **现象** | query 挂起或 init 失败后整页永久 skeleton / 无法交互 |
| **根因** | `productsLoaded` / `!queryComplete` 与 `querying` 混用；init 失败未 mark loaded |
| **修复** | loading **仅绑 `querying`**；init/query 失败仍展示本地 catalog + partial hint；余额卡 refresh spinner，catalog 始终可见 |
| **案例** | Fanioo `qa-polish-session` · Wardio `coin-store-polish` · Bakioo `coin-store-polish`（2026-07-03） |

## 关联

- **h5_shell 内购（币在 H5、finish 在壳）**：[[2_领域/cursor-ios-batch-流水线/h5-shell-iap-grant-then-finish-pitfalls-20260720]] — grant-then-finish 握手 + txnId 幂等（本页是 Flutter 单栈页面态；h5_shell 跨端边界另见此篇）
- A 面 #07：`2_领域/App-Store-审核风控/a面研发checklist/07-Flutter内购loading/SKILL.md`
- B 面内购监听：`2_领域/App-Store-审核风控/b面合并checklist/11-内购监听/SKILL.md`

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
