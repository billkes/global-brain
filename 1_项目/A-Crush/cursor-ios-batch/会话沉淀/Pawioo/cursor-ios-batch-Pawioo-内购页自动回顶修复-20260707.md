# Pawioo · 内购页自动回顶修复

> 日期：20260707 · 活跃包 · `h5_shell` · 工作区 `output/Pawioo-Flutter/Pawioo/`

## 背景

Coin Store 页用户向下滚动浏览商品包时，页面会**自动跳回顶部**，无法连续浏览 Regular packs / Limited promo 区域。

## 问题根因

| 触发点 | 行为 | 后果 |
|--------|------|------|
| `/store` afterMount | `loadCatalog()` 异步回调里调用 `U.router.dispatch()` | 整页 `root.innerHTML` 重绘，scrollTop 归零 |
| `handleProduct` 购买成功回调 | 同样 `U.router.dispatch()` | 购买后余额更新时也回顶 |

此前 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-H5美化与安全区与内购滚动-20260707]] 已修复「无法滚动」与 debug 刷屏；本次为**滚动位置被异步重渲染冲掉**的独立问题。

## 修复方案

新增 `NS.ui.store.refreshView()`，**就地更新 DOM**，不触发整页 dispatch：

1. 保存 `#paaow-store-scroll` 的 `scrollTop`
2. 更新 `.c-paaow-store-balance-value`（余额）
3. 遍历 `[data-product]`，更新 `.c-paaow-store-sku-coins` / `.c-paaow-store-sku-price`（catalog 价）
4. 恢复 `scrollTop`

辅助方法：`_skuById`、`_skuCoins`、`_skuPrice`（复用 `IAP_REGULAR` / `IAP_PROMO` + `store.catalog`）。

## 改动文件

| 文件 | 变更 |
|------|------|
| `assets/paaow_vault/paaow_panels/paaow_core.js` | `store` 对象新增 `refreshView` 及 SKU helper |
| `assets/paaow_vault/paaow_panels/paaow_render.js` | `loadCatalog` 回调、`handleProduct` 购买回调改为 `refreshView()` |

## 验证

- [ ] 进入 Coin Store 向下滚动，等待 catalog 加载完成后仍保持当前滚动位置
- [ ] 购买成功后余额更新，滚动位置不跳顶
- [ ] App Store 本地化价格正确刷新（非整页闪动）

## 关联领域笔记

- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §5

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
