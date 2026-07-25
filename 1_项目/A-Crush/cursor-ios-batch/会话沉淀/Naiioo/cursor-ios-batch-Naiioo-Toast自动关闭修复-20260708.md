# Naiioo — Toast 自动关闭修复（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · component kit `shell/bridge_toast`

## 背景

Settings 页触发内购失败后，底部 Toast（`Purchase failed.`）一直残留，用户误以为提示不会自动关闭。

## 问题诊断

| 项 | 说明 |
|----|------|
| **现象** | 约 4s 后 Toast 文案仍可见，底部卡一条带红边的提示条 |
| **JS 逻辑** | `showSnack()` 已有 `setTimeout` 移除 `c-zsnar-snack--visible`（失败 4000ms / 成功 3200ms），逻辑正常 |
| **根因** | CSS 隐藏态仅用 `transform: translateY(120%)`，未计入 `bottom: calc(tabbar-h + safe-bottom + 12px)` 锚点偏移；元素只下移自身高度 120%，仍露在屏幕底部 |

## 修复

**文件**：`Naiioo/assets/zsnar_vault/zsnar_baseline.css`

```css
.c-zsnar-snack {
  transform: translateY(calc(100% + var(--zsnar-tabbar-h) + var(--safe-bottom) + 28px));
  pointer-events: none;
}
.c-zsnar-snack--visible {
  transform: translateY(0);
  pointer-events: auto;
}
```

- 隐藏位移 = 自身高度 + tabbar + safe-area + 间距，完全移出可视区
- 隐藏态禁用 `pointer-events`，避免挡住底部操作

## 关联代码

- `zsnar_core.js` → `showSnack()`、`handlePurchase()` 失败分支 `showSnack('Purchase failed.', true)`
- kit 选型：`shell/bridge_toast`（H5 portal Toast，非 Material SnackBar）

## 验证

1. Settings → Coin Store → 触发购买失败
2. Toast 滑入后约 4s 应完全消失，底部无残留条

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
