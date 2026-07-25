# Stoioo · 复盘 fix 勿照抄他包 layout（20260708）

> 用户约束：**请注意你不能照抄。** 适用于 h5_shell 跨包防范时只抄机制、不抄 UI。

## 背景

Stoioo 防范 Naiioo 踩坑时，Agent 将 Welcome 改成 flex 全屏 + relative 底栏 CTA，与 Naiioo Consent Pass 方案趋同，违背 Stoioo `本包视觉锁.json`。

## 现象

- safe area 修完后 Welcome 结构像 Naiioo：flex column、CTA 非 fixed。
- 视觉锁要求 `layoutVariant: hero-hex-brand`、`ctaVariant: bid-green-pinned`，与 Naiioo `lacquer-consent-pass` 不同。

## 原则

| 层 | 可否复用他包 | 说明 |
|----|-------------|------|
| 机制 | ✅ | Native inset 注入、boot 时序、wkwebview pin、路由 dispatch |
| 布局/CSS 结构 | ❌ | 须读 **本包** `welcomeSpec` / `navigation` / deck token |
| 文案/组件形态 | ❌ | trust、legal 容器、hero 裁切（hex vs 票据 vs 分栏）每包不同 |

## 本包纠正

- 撤回 flex + relative CTA；恢复 fixed pinned + 渐变。
- 函数命名 `syncShellInsets`（写本包 `--safe-*`），避免与他包 `applySafeArea` 同名同构混读。
- safe area 只动 inset 变量与 padding 计算，不改 canon 规定的 layoutVariant。

## 反模式

- 「Naiioo 这样修好了」→ 整段 CSS/HTML 粘贴到 Stoioo
- 为修 inset 把 `ctaVariant: bid-green-pinned` 改成 flex 底栏
- 忽视 `本包视觉锁.json` 只抄 `_sessions/Naiioo/` 会话摘要

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-safe-area-welcome-20260708]]
- 领域：[[2_领域/cursor-ios-batch-流水线/welcome-gate-canon-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
