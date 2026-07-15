# Seriyy Vault Usage 美化 · Soft UI · fixed 顶栏遮挡

> 2026-07-16 · 包：Seriyy · 页：`/usage/:id`（`VaultUsageView`）

## 诉求

美化专辑使用详情页（Coffee 等），提升花纹壁纸上的文字对比度；用户反馈首版美化不合格，且标题区盖住主内容。

## 首版失败点

1. **顶栏遮挡**：`.vault-usage-page.page-stack` 写死 `padding: 0 …`，覆盖 `.page-stack` 的 `var(--turcd-page-inset-top)` → fixed TopBar 压住 Hero
2. **视觉过重**：多层磨砂 panel 堆叠，层次杂乱，对比度仍不够稳

## 修复（ui-ux-pro-max）

Skill 检索结论：

| 域 | 结论 |
|----|------|
| style | Soft UI Evolution：单表面、软阴影、WCAG AA 对比 |
| ux | Fixed nav 必须用与顶栏等高的 `padding-top` |
| web | Safe area + page inset 不可被页面样式清零 |

落地：

1. 恢复  
   `padding: calc(var(--turcd-page-inset-top) + var(--turcd-page-content-gap)) 16px calc(16px + var(--safe-bottom))`
2. Soft UI：整页内容收进**单层**白底表面（暗色半透明卡），去掉 panel 套娃
3. 标签 `#334155`、正文 `#0F172A`；Activity / Timeline 用分割线分区
4. Hero 封面改用 `VaultSeriesCover`（最新 keep + Collected on 遮罩）

## 文件

- `Seriyy/h5/src/views/VaultUsageView.vue`
- `Seriyy/h5/src/styles/app-pages.css`
- `Seriyy/h5/src/components/VaultSeriesCover.vue`（复用）

## 铁则（复述）

页面覆盖 `.page-stack` / `.page-shell` 时：**禁止**把 `padding-top` 写成 `0`；必须保留 `var(--{prefix}-page-inset-top)`。详见领域 pitfalls。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Seriyy]]
- 相关：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
