---
name: check-flutter-iap-loading
description: >-
  A 面研发 check 第 7 步：检测并修复单个 Flutter 工程内购页 loading 不消失问题。
  覆盖进页 query 商品、购买弹窗/遮罩、取消/失败/重复单后 loader 未关闭、
  purchaseInProgress 与 onStateChanged 联动。
  当用户提到「内购 loading」「内购无限转圈」「purchase loader」「Coin Store 卡住」
  「内购页 loading」「IAP loading」「内购充值卡死」「spinner 不转」时使用。
---

# 07 Flutter 内购 Loading

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

## 现象

| 场景 | 表现 |
|------|------|
| 进内购页 | 顶部/整页 loading 一直转，商品列表不出现 |
| 点 Buy 后 | **整页卡死**、spinner **不转**、Apple 支付 **不出现**（showDialog await 死锁） |
| 点 Buy 后取消 Apple 支付 | 「Processing purchase…」弹窗/遮罩不消失 |
| 购买失败 / 重复单 | 同上，页面被 loader 挡住 |

**根因（常见）**：

1. **进页 query**：`_querying = true` 后无 `finally` 置 false，或 `queryProductDetails` 异常未收尾。
2. **购买 loader**：`showLoader` 后仅在「加币成功」或 `buyConsumable` 抛错时 `hideLoader`；`purchaseStream` 收到 cancel/error/duplicate 时 service 已 `_finishPurchaseCycle()`，但 **view 的 `onStateChanged` 未监听 `!purchaseInProgress` 去关 loader**。
3. **误 pop 路由**：`onStateChanged` 里 `_tryPopLoader()` 条件过宽（`!buying && !loaderShown`），**进页 query init** 也会触发 → **内购页闪退**。须 view 侧 **`_loaderVisible` 仅 showDialog 后为 true** 才 pop（详见 `Flutter-iap-storekit-pitfalls.md` §进页 init 误 pop）。
4. **showDialog await 死锁**：`showLoader` 内 **`await showDialog`** → 须 pop 才返回；`buyConsumable` 在 `await showLoader()` **之后** → Apple 支付永不弹出 → loader 永不关。详见 `Flutter-iap-storekit-pitfalls.md` §购买中 loading · **Inkloo 2026-07-02**。

Reioyy 等少数包用 `while (deBuying)` 轮询 + `_deHidePurchaseLoader`，不走路径 2，属合规变体。

### StoreKit 查询失败仍展示 catalog

| 项 | 说明 |
|----|------|
| **现象** | 模拟器 / 未配置 IAP 时 `queryProductDetails` 失败或返回空，内购页空白 |
| **根因** | 产品要求（`工具包Flutter产品要求.md`）：须展示**本地 catalog**（价格/金币数），StoreKit 仅用于 overlay 真实价格 |
| **修复** | query 失败或 `notFoundIDs` 非空时仍 `setState` 渲染本地 `IapProduct` 列表；query 须在 `finally` 清 `_querying` |
| **适用** | 工具包批次（Nibioy / Annioo / Slidoo / Quotoo 等） |

### 用户取消购买（storekit2_purchase_cancelled）

| 项 | 说明 |
|----|------|
| **现象** | Apple 支付弹窗点取消后控制台 `Unhandled Exception: storekit2_purchase_cancelled` |
| **根因** | StoreKit 2 取消以异常抛出，未 catch |
| **修复** | `buyConsumable` / purchase 调用处 catch 该异常（及 `PlatformException`），静默结束流程并 `hideLoader` / **`vnFinishPurchaseCycleAr()`**；**不算购买失败**，勿弹错误 Toast |
| **Provider 模式** | `VnIapLaneAr`：`vnIsPurchaseCancelAr` 识别 code/message；`vnFinishPurchaseCycleAr()` 置 `purchaseInProgress=false` + `notifyListeners`；stream 侧 `error`/`canceled` 同样 finish + `completePurchase` |
| **适用** | 所有 StoreKit 2 + `in_app_purchase` 包 |
| **案例** | Treloo `vn_iap_lane_ar.dart` + `test/a_side/iap_cancel_test.dart`（2026-07-01） |

### showDialog await 死锁（点 Buy 整页卡死）

| 项 | 说明 |
|----|------|
| **现象** | 点 Buy → Processing 弹窗出现 → **卡死**、spinner 不转、Apple 支付不出 |
| **根因** | `await showDialog` 在 `buyConsumable` 之前；dialog pop 依赖 purchase 终态，purchase 依赖 buyConsumable |
| **修复** | `showDialog(...)` **勿 await**；`await WidgetsBinding.instance.endOfFrame`；loader 用 **`CircularProgressIndicator`**（勿静态 `FaIcon(spinner)`） |
| **适用** | 所有 showDialog 作购买 loader 的内购页 |
| **案例** | Inkloo `uy_coin_store_view_pj.dart`（2026-07-02）；沉淀 **`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-内购充值卡死.md`** |

### font_awesome_flutter 版本锁

| 项 | 说明 |
|----|------|
| **现象** | `flutter pub get` / analyze 报 `Color.withValues` 不存在 |
| **根因** | `font_awesome_flutter` **10.9+** 依赖较新 Flutter SDK API |
| **修复** | 旧 SDK 批次锁定 **`font_awesome_flutter: 10.4.0`**（或升级 Flutter SDK） |
| **适用** | 内购页用 FontAwesome 图标的工具包 |

### 沙盒改 SKU：优先 Dart 硬编码 catalog

| 项 | 说明 |
|----|------|
| **诉求** | 联调时改 productId 测 ASC / StoreKit，不想 runtime 读 `assets/iap-products.json` |
| **做法** | 独立 `*iap*catalog*.dart` const 列表；Presenter 同步加载；**上架前** ID 与 `iap-catalog.generated.md` 一致 |
| **详见** | `2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls.md` §沙盒测 SKU；Steepo `rised_iap_catalog.dart` |

## 硬性规范

| 禁止 | 必须 |
|------|------|
| `onStateChanged: () => setState(() {})` 且内购页有购买 loader | `onStateChanged` 内在 `!purchaseInProgress` 时调用 `_hideLoader*` |
| query 方法只 try 无 `finally` 清 `_querying` | `finally { _querying = false; onStateChanged(); }` |
| 仅 `onCoinBalanceChanged` 关 loader | cancel/error/duplicate 也须关 loader |
| 进内购页在 `main.dart` 注册 `purchaseStream.listen` | 懒加载：仅进入 Coin Store 页时 init + listen |
| 购买中无全屏遮罩 | 点 Buy 后 **`ModalBarrier` + `CircularProgressIndicator`**（或等价 overlay），`purchaseInProgress` phase 控制显隐 |
| **`showLoader` 内 `await showDialog`** | **`showDialog(...)` 勿 await**；仅 `await endOfFrame` 后调 `buyConsumable`；见 IAP pitfalls §购买中 loading |
| `_tryPopLoader` 在 `!buying && !loaderShown` 时无条件 `Navigator.pop` | 仅 **`_loaderVisible==true`**（showLoader 后）才 pop；见 IAP pitfalls §进页 init 误 pop |

## 检测

### Step 1: 是否存在内购页

```bash
rg -l 'in_app_purchase|InAppPurchase|purchaseStream' <项目>/lib --glob '*.dart'
rg -n 'Coin Store|buyConsumable|TokenStore|IapStore|PurchaseLayer' <项目>/lib --glob '*.dart'
```

无内购能力 → **N/A**，跳过本步。

### Step 2: 进页 query 是否可收尾

```bash
rg -n '_querying|queryingFe|queryingao|queryingxb|_deQuerying' <项目>/lib --glob '*.dart'
rg -n 'queryProductDetails|deQueryProducts|_queryFeProducts|_queryProductsaO|_queryProductsxb' <项目>/lib --glob '*.dart' -A 25
```

| 情况 | 判定 |
|------|------|
| query 方法无 `finally` 且 `_querying = false` | ❌ |
| Store 不可用 early return 但未在 `finally` 清 querying | ❌ |
| 有 `finally` 清 querying | ✅ |

### Step 3: 购买 loader 是否在流程结束时关闭

```bash
rg -n '_hideLoader|_hideFeLoader|_deHidePurchaseLoader|showLoader|showFeLoader|_showLoader' <项目>/lib --glob '*.dart'
rg -n 'await showDialog' <项目>/lib --glob '*store*' --glob '*coin*' --glob '*iap*'
rg -n 'onStateChanged|onStateFeChanged' <项目>/lib --glob '*store*' --glob '*purchase*' --glob '*iap*' --glob '*token*'
```

| 情况 | 判定 |
|------|------|
| showLoader / uyShowLoader 回调内 **`await showDialog`** | ❌ 死锁风险 |

| 模式 | 正确写法 |
|------|----------|
| Vinioo / Claiyy | `onStateChanged*: () { setState(...); if (!purchaseInProgress*) _hideLoader*(); }` |
| Skiioy | `if (!purchaseFeInProgress && loaderFeShown) { _hideFeLoader(); markFeLoaderHidden(); }` |
| Reioyy | `while (deBuying) { await delay; }` 后 `_deHidePurchaseLoader()`；stream 里 cancel/error 须 `_deEndPurchaseFlow()` |
| **Provider / Treloo** | `ChangeNotifier` + `Consumer`：`vnLockedAr = purchaseInProgress` 锁 UI；lane 内 **`vnFinishPurchaseCycleAr()`** 在 cancel catch 与 stream 终态调用；overlay 绑同一 flag |

| 情况 | 判定 |
|------|------|
| 有购买 loader，`onStateChanged` 仅 `setState` | ❌ |
| 仅成功回调 `onCoinBalanceChanged` 关 loader | ❌ |
| 符合上表任一合规模式 | ✅ |

### Step 4: 监听注册时机（简要）

```bash
rg -n 'purchaseStream\.listen' <项目>/lib --glob '*.dart'
```

| 情况 | 判定 |
|------|------|
| `main.dart` 或 App 根 Widget init 里 listen | ❌（见 `b面合并checklist/11-内购监听`） |
| 仅内购 store presenter/service `initStore` 里 listen | ✅ |

### Step 5: 自动校验（推荐）

```bash
python3 scripts/audit_iap_loading.py <项目>
```

脚本路径：本技能目录 `07-Flutter内购loading/scripts/audit_iap_loading.py`。退出码：`0`=通过，`1`=有问题。

### 判定输出

```
| 类型 | 数量 | 说明 |
|------|------|------|
| query 无 finally 收尾 | N | 文件:方法 |
| 购买 loader 未联动 onStateChanged | M | 文件 |
| showLoader 内 await showDialog | L | 文件:行号 |
| main 过早 listen | K | 文件:行号 |
```

无问题 → ✅ N/A 或 ✅ 通过。

## 修复

1. **进页 query**（presenter/service）：

   ```dart
   Future<void> _queryProducts() async {
     _querying = true;
     onStateChanged();
     try {
       if (!await _iap.isAvailable()) return;
       // queryProductDetails ...
     } catch (e) {
       debugPrint('[IAP] query failed: $e');
     } finally {
       _querying = false;
       onStateChanged();
     }
   }
   ```

2. **购买 loader**（store view，Vinioo/Claiyy 模式）：

   ```dart
   onStateChanged: () {
     if (!mounted) return;
     setState(() {});
     if (_service != null && !_service!.purchaseInProgress) {
       _hideLoader();
     }
   },
   ```

   Skiioy 模式保留 `loaderFeShown` + `markFeLoaderHidden()`。

3. **showDialog 购买 loader**（勿阻塞 buyConsumable）：

   ```dart
   uyShowLoaderPj: () async {
     if (!mounted) return;
     _loaderVisible = true;
     showDialog<void>(context: context, barrierDismissible: false, ...);
     await WidgetsBinding.instance.endOfFrame;
   },
   ```

   Service：`await showLoader()` → `buyConsumable()`（showLoader 须非阻塞返回）。

4. **Reioyy 模式**：确认 `_deProcessOne` 对 cancel/error/canceled 均调用 `_deEndPurchaseFlowEi()`；`_deBuyEi` 在 `while (deBuying)` 结束后 `_deHidePurchaseLoaderEi()`。

5. **验证**：

   ```bash
   python3 scripts/audit_iap_loading.py <项目>
   flutter analyze <项目>/lib
   ```

6. **手工复现**（必做）：进 Coin Store → 等列表出现 → 点 Buy → **loading 会转且 Apple 弹窗出现** → **取消** → loader 须立即消失；再试 **成功购买** → loader 消失且余额更新。

## 提交信息

```
fix(iap): 修复内购页 loading 不消失 / 充值卡死

- query 商品在 finally 中清除 querying 状态
- showLoader 内 showDialog 勿 await，避免阻塞 buyConsumable
- 购买 cancel/error/重复单时通过 onStateChanged 关闭 loader
```

## 常见模式（参考）

| 模式 | 处理 |
|------|------|
| `onStateChanged: () => setState(() {})` | 加 `!purchaseInProgress` → `_hideLoader()` |
| Skiioy Overlay loader | `onStateFeChanged` 里判 `loaderFeShown` |
| Reioyy AlertDialog loader | 保持 while + stream 结束 `_deEndPurchaseFlow`；**showDialog 勿 await** |
| showLoader 内 `await showDialog` | 改 fire-and-forget + `endOfFrame`；loader 用 `CircularProgressIndicator` |
| 整页 querying  spinner（Skiioy） | query 仍须 finally；与购买 loader 分开处理 |
| `PurchaseStatus.pending` 长期不回调 | 四包共有低概率风险；可文档注明，非本步必改 |

## 附加资源

- 校验脚本：[scripts/audit_iap_loading.py](scripts/audit_iap_loading.py)
- 内购监听时机：`b面合并checklist/11-内购监听/SKILL.md`

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
