# 会话 · Reviio-Swift IAP 支付审计与 grant-then-finish 重构

> 仓库 `Reviio-Swift`（`h5_swift_shell` · Vue 3 + Vite + Swift WKWebView · `wykna` 前缀）。不在 `cursor-ios-batch/task.csv`/`output/` → 归档。日期 2026-07-20。

## 起因

广场页「Test Purchase」测支付显示**超时**。用户描述：密码还没输完就超时。

## 排查与结论

1. **首个误判（已撤）**：一度把 QA SKU `311400` 当非真实商品短路 mock；用户指正 311400 是已配置测试商品，撤回。
2. **超时真因**：H5 `bridge/index.ts` 对所有调用套 `CALL_TIMEOUT_MS=15000`。购买是用户交互流程（弹 StoreKit 支付框、输密码），15s 到点 H5 先 `reject('TIMEOUT')` 并弃 pending；原生买成功回调回来已成无主被丢弃 → 显示超时。
3. **对齐流水线规范**：真实支付**禁 App 侧超时**（`内购页方案.md`/事故复盘：输密码久 → 报 took too long 但已扣款）。→ 支付类 bridge 调用改为**不设前端超时**，仅等 Store 终态。

## 全链路审计（对照最佳实践发现的深层问题）

| 严重度 | 问题 | 修复 |
|--------|------|------|
| P0 | `Transaction.updates` 只 finish 不发币 → 中断购买丢币 | 监听器改 `report()` 推 grant |
| P0 | `finish` 早于 H5 落库 → 回调丢即丢币 | grant-then-finish：finish 延到 H5 ack 后 |
| P0 | 消耗型 restore 因 auto-finish 恒空 | 不再 auto-finish，重投自愈 |
| P1 | H5 加币无幂等键（纯 `+=`） | 持久化 `creditedTxns`，按 txnId 幂等；账本记 txnId |
| P1 | pending/deferred 被当失败 | `purchase` 返回 `{status:'pending'}`，提示待批准 |
| P1 | 交易监听启动过晚 | 壳 handler init 即注册监听 |
| P1 | 支付中未全局锁定 | StoreView 全屏不可关闭遮罩 + 全部按钮 disabled |

## 实施（Reviio-Swift 改动）

- H5：`bridge/index.ts`（事件通道 `reviioBridgeEvent`+缓冲、支付免超时）、`bridge/api.ts`（`PurchaseAck`/`CoinGrant`/`finishTransaction`/`onCoinGrant`）、`bridge/stub.ts`、`store/index.ts`（订阅 grant + 幂等 `applyGrant` + purchasePack/restore 重写）、`store/persistence.ts`、`store/types.ts`、`env.d.ts`、`views/StoreView.vue`（遮罩）、`views/PlazaView.vue`（探针适配）
- 原生：`rk_iap_manager_dg.swift`（grant-then-finish：`onGrant`/`pendingFinish`/`report`/`finish`/`purchase` 返回 outcome/`restore` 重投/监听不 finish）、`fr_web_bridge_handler_em.swift`（grant 路由 + 事件缓冲到 `shellReady` flush + `finishTransaction` action）
- 验证：`vite build` ✓（1614 模块）、lint 清；原生未在此环境 `xcodebuild`（无签名，需 xcodegen），已逐行核对语义/并发。

## 规范回写（cursor-ios-batch）

- `docs/H5壳IAP协议.md`：新增 **§5 grant-then-finish（所有 runtime 必读）** + 职责切分补 Swift/OC + §6 自检升级
- `docs/H5壳Flutter交付自检清单.md` §4 IAP 扩 7 条
- `docs/文档索引.md` 描述标注

## 未做（P2 建议）

- 未知商品 `coins()` 返回 0 → 建议报错而非静默 0 币
- restore 错误细分 `canMakePayments`/家长控制文案

## 导航

- 索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Reviio]]
- 规范（canonical）：[[2_领域/cursor-ios-batch-流水线/h5-shell-iap-grant-then-finish-pitfalls-20260720]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
