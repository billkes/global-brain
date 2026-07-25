# Paiooi audit-7 IAP loading（2026-07-04）

## 结论

Redux 批次内购 query 用 `dispatch(piaiiQueryingii: true)` 时，`audit_iap_loading.py` 的正则（`_querying = true`）可能 **误 PASS**；人工须仍查 `finally { dispatch querying:false }`。

## Paiooi 合规点

- `piaii_token_mesh_gate.dart`：`piaiiQueryiiProducts` 已改 `try/catch/finally` 统一清 querying。
- 购买：`purchaseInProgress` + `PiaiiPurchaseiiOverlay`（`ModalBarrier` + `CircularProgressIndicator`），非 `await showDialog`。
- `storekit2_purchase_cancelled` / stream cancel·error·duplicate 均 `piaiiFinishiiPurchaseCycle()`。
- `purchaseStream.listen` 仅在进 Coin Store 懒 init。

## 勿

- App 侧 `.timeout()` / `Timer` 结束支付 loading。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
