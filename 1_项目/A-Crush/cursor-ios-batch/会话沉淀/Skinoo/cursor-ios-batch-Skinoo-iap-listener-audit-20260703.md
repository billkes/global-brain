# Skinoo A 面 IAP 监听时机审计（2026-07-03）

## 结论
- **PASS**：入口无 `purchaseStream.listen`；唯一注册点在 GemStore 页 `initState` → `iksInitLazyMe()`。
- **风险**：订阅仅在 `IkbsyIapIksBlocby.close()` 取消，GemStore `dispose` 未 cancel；首次进商店后监听常驻至进程结束，可能抢占 B 面事件。

## 位置
- 监听：`lib/ikbsy_skinoo/ikbsy_prism_flow/ikbsy_mod_prism_flow/ikbsy_iap_iks_bloc_kp.dart:82`
- 触发：`lib/ikbsy_skinoo/ikbsy_spark_flow/ikbsy_mod_spark_flow/ikbsy_gem_iks_store_kp.dart:23`

## marker
- 已在 `purchaseStream.listen` 前注入 `print('>>>>> A面内购监听');`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
