# Pawioo · 内购页滑动误触支付修复

> 日期：20260707 · 活跃包 · `h5_shell` · 工作区 `output/Pawioo-Flutter/Pawioo/`

## 背景

Coin Store 验收反馈：用户在 hex 商品网格或 Promo 票券区**滑动浏览**时，容易误触发 App Store 购买流程。

## 问题根因

| 项 | 说明 |
|----|------|
| **现象** | 手指从商品 tile 上滑过/list 滚动结束时拉起支付 |
| **根因** | `paaow_entry.htm` 对 `[data-product]` 绑定**无条件** `touchend` → 直接 `handleProduct`；Coin Store 几乎整页为可点 tile，滚动起手/落点常落在 button 上 |
| **历史** | 此前为修复「scroll 后点击无反应」（§7 fix B）加了 touchend 兜底，未区分 scroll vs tap |

## 修复

### 文件

`assets/paaow_vault/paaow_entry.htm`

### 方案：`bindStoreProductTapGuard`

1. **移除** 无条件 `[data-product] touchend` 购买
2. **新增** pointer 手势守卫：
   - `pointerdown` 记录起点、`pointerId`、滚动容器初始 `scrollTop` / `scrollLeft`
   - `pointermove` 位移超 **12px** → 取消手势
   - `pointerup` 仅在**未超位移**且**滚动容器未滚动**（阈值 **3px**）时调用 `handleProductTap`
3. **滚动容器**：
   - 纵向：`#paaow-store-scroll`
   - 横向：`.c-paaow-store-ticket-rail`（Promo 票券）
4. **防双触发**：`pointerup` 已处理时，`click` 通过 `__paaowProductTapHandled(pointerId)` 跳过

### 与 §7 的关系

- §7 fix B（touchend 兜底）解决 synthesized click 被 `blockFastDoubleTap` 吃掉
- 本修复将购买触发改为 **scroll-aware tap**，二者并存：守卫后的 `pointerup` 仍不依赖 click

## 验证清单

- [ ] hex 网格快速上下滑动 → 不弹支付
- [ ] Promo 票券区左右滑动 → 不弹支付
- [ ] 轻点商品 tile → 正常 Processing + App Store
- [ ] scroll 结束后 intentional tap 仍有效

## 关联领域笔记

- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §7 · §10
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页点击加载与差异化重构-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
