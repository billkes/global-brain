# Stoioo — 充值成功后刷新底层页金币显示（2026-07-08）

> 活跃包 · `output/Stoioo-H5/Stoioo/` · `h5_shell` · Coin Store Portal

## 现象

Settings 等 Tab 页打开 Coin Store（Portal 弹层）→ Sandbox 购买成功 → 关店回底层页，**金币余额仍显示旧值**，需手动切 Tab 才更新。

## 根因

| 项 | 说明 |
|----|------|
| Coin Store 形态 | `OVERLAY_PATHS` Portal，非 hash 子路由 |
| 关店路径 | `closePortal()` → `history.back()`，底层页 DOM **未重绘** |
| 数据已写入 | Native/Dart 发币 + H5 `localStorage` 余额已更新，仅 UI stale |

同类：`unlockSplit` 成功后已补 `router.dispatch()`；购买成功链路漏补。

## 修复

| 文件 | 改动 |
|------|------|
| `rvszp_entry.htm` · `handlePurchase` | 成功回调末尾：`showBarrier(false); closePortal(); router.dispatch();` |

## 验收

- [ ] Settings → Coin Store → 购买 Scene00 → 回 Settings 金币即时 +95
- [ ] 取消购买 → 无多余 dispatch，余额不变
- [ ] Split Compare unlock 仍正常刷新

## Git

| Repo | Commit | 说明 |
|------|--------|------|
| Stoioo-H5 | `925c012` | fix(h5): 充值成功后刷新底层页金币显示 |

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-IAP查表发币与交易幂等-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-CoinStore台账布局与骨架屏组件规范续补-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §Portal 关层后 dispatch

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
