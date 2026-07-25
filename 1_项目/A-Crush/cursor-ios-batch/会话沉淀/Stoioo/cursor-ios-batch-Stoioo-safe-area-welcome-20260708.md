# Stoioo · H5 Shell safe-area 注入与 Welcome 首屏安全距（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · 活跃批次 87-0703-0705

## 现象

- Welcome 首屏顶部贴近状态栏，底部 CTA 贴近 Home Indicator。
- H5 已写 `--safe-top/bottom: env(safe-area-inset-*)`，WKWebView 内常为 0。

## 根因

| 项 | 说明 |
|----|------|
| env() 失效 | Flutter 全屏 WKWebView 内 `env(safe-area-inset-*)` 不可靠 |
| 注入时序 | boot + dispatch 早于 Native `getDeviceInfo`，首屏按 inset=0 布局 |
| 布局规格 | 本包 `welcomeSpec` 为 `hero-hex-brand` + `ctaVariant: bid-green-pinned`，须 fixed CTA，不能为修 safe area 改成他包 flex 底栏 |

## 修复

### 机制（可跨包复用）

- Dart `_rvReadSafeAreaInsetsZp()`：`max(padding, viewPadding)` 经 `getDeviceInfo.safeArea` 返回。
- H5 `syncShellInsets(info)`：boot 前写入 `--safe-*`；失败仍 fallback 启动。

### Stoioo 表达层（按视觉锁，勿照抄 Naiioo）

- Hero：`margin-top: var(--safe-top)`；`height: calc(40vh - var(--safe-top))`；保留 hex `clip-path`。
- CTA：恢复 **fixed** + 渐变底栏 + `padding-bottom: calc(space + safe-bottom)`（`bid-green-pinned`）。
- 页面主体：`padding-bottom` 预留 fixed CTA 高度，避免协议区被挡。

## 产出文件

- `Stoioo/assets/rvszp_vault/rvszp_entry.htm` — `syncShellInsets`、Welcome CSS
- `Stoioo/lib/.../rv_bridge_rv_glyph_zp.dart` — `safeArea` 读取（既有）

## 验收

- [ ] 真机 Welcome：Hero 不贴灵动岛；CTA 不贴 Home Indicator
- [ ] CTA 仍为 fixed pinned，非 flex 底栏
- [ ] Tab / header / footer-pinned 同步吃到 `--safe-*`

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-复盘fix勿照抄他包-20260708]]
- 领域：[[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §1
- 领域：[[2_领域/cursor-ios-batch-流水线/welcome-gate-canon-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
