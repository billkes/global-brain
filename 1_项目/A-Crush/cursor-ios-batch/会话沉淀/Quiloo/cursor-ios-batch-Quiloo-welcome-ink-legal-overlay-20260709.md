# Quiloo · Welcome 墨滴 / Legal 宣纸 / Overlay 无抖（20260709）

> 已归档 · `output/Quiloo-Swift/Quiloo/` · `h5_swift_shell` · 主文件 `h5_site/pyquy_entry.htm`

## 背景

build.agent 完成后，本对话接续：Welcome 滚动盖印、Legal 包级差异化、P0 壳层预防、欢迎页墨滴交互与弹窗打开时底层页抖动。

## 交付摘要

### 1. P0 壳 / H5 入口（预防 Hathoo 类问题）

| 项 | 改动 |
|----|------|
| 入口 URL | `PyquyShellConfig.swift` 完整 dev/prod URL，禁 DEBUG 目录 URL |
| WebView | `NWPathMonitor` 断网重试、4xx 处理、`contentInsetAdjustmentBehavior = .never` |
| 键盘 | `PyquyWebViewDeflavor.swift` accessory strip |
| Safe area | `applySafeArea()` boot 注入 |
| 登记 | `本包登记信息.json` URL 对齐 |

### 2. Welcome Gate（`c-pyquy-welcome`）

- 三幕滚动（起笔/行笔/收笔）+ 顶栏 ink progress + 滚到底解锁「汉」印章 + CTA `Stamp & Enter`
- `store.welcomeScrolledEnd` / `store.welcomeAgreed` 驱动 CTA
- `welcome-trust` `<ul><li>` 保留 Welcome Gate Canon

### 3. Legal / 弹层 · 宣纸体系（`semi-raw-xuan`）

- **重仪式** Legal：`c-pyquy-legal-card--xuan` · 竖排「契」· 印章关闭「收」
- **中决策** Dialog / Filter sheet · **轻提示** Snack / Barrier
- 正文仍走 `formatLegalBody` + `pyquy_legal_bundled.js`
- `本包视觉锁.json` → `welcomeSpec.legalModalStyle: semi-raw-xuan`

### 4. Welcome 墨滴 + Canvas 渗化

| 层 | z-index | 说明 |
|----|---------|------|
| Canvas 渗化 | 1（内容下） | 9 椭圆叠加水色渐变，不压暗 UI |
| 欢迎 scroll | 3 | 文字/按钮在上 |
| 墨滴 core | inkfx 内 z-index 2 | 12px，仍在 UI 下 |
| inkbar | 5 | 顶栏进度 |

- 坠落：`pyquy-welcome-ink-fall` 自顶落下
- 渗化：Canvas `paintInkStain`，落地 `inkImpact` 脉冲 + 滚动 `inkPosY(scrollTop)` 扩散
- **上限**：`#pyquy-welcome-gate-head` 上方 **56px**（`inkPledgeGap`），滚到底不落到 Enter 按钮

### 5. Overlay 路由 · 欢迎页不抖

**现象**：开/关 Legal 时欢迎页 `innerHTML` 重绘 + `u-pyquy-enter` + `restoreWelcomeSnap` → 底层抖一下。

**修复**（`U.router.dispatch`）：

```text
打开 #/legal（base=/welcome 且 DOM 仍在）
  → 仅 append/更新 [data-pyquy-overlay]，welcome DOM 不动
  → .c-pyquy-welcome.is-overlay-open 锁 scroll

关闭 → #/welcome 且 overlay 存在
  → 只 remove overlay，不重绘 welcome
```

保留：`captureWelcomeSnap` / `dismissOverlay` 作非 welcome base 的 fallback。

## 关键文件

- `Quiloo/h5_site/pyquy_entry.htm` — Welcome / Legal / router / ink FX
- `Quiloo/本包视觉锁.json`
- `Quiloo/Quiloo/PyquyShellConfig.swift` · `PyquyRootController.swift` · `PyquyWebViewDeflavor.swift`

## 本地调试

```bash
cd Quiloo/h5_site && python3 -m http.server 8080 --bind 0.0.0.0
# 浏览器 http://127.0.0.1:8080/pyquy_entry.htm
# App: PyquyShellConfig dev URL（局域网 IP）
```

## 未做 / 后续

- Git commit（用户未要求）
- `verify_h5_overlay_stack` 是否需扩展「welcome DOM preserve」检测 — 待批次 gate 评估

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Quiloo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Quiloo/cursor-ios-batch-quiloo-h5-swift-shell-20260709]]
- [[2_领域/cursor-ios-batch-流水线/h5-overlay-router-stack-20260707]] §Welcome overlay 底层不重绘
- [[2_领域/cursor-ios-batch-流水线/h5-legal-modal-ui-kit-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
