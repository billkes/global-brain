# Stoioo — Script Detail / Adapt Flow 风味滚动条去风味（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `rvszp` · S05 Script Detail · Adapt Flow

## 现象

模拟器验收两页右侧出现 **iOS 系统风味纵向滚动条**：

1. **Petal & Poison**（`/scripts/:id`）— 丰富化后 4 张 panel-card + footer-pinned
2. **Adapt Flow**（`/scripts/:id/adapt`）— 8 条 expansion + Save CTA

## 根因

| 项 | 说明 |
|----|------|
| 滚动容器错位 | `.c-rvszp-page` 仅 `min-height:100dvh`，内容超高时由 **body / WKWebView scrollView** 滚动 |
| CSS 无效 | 全局 `::-webkit-scrollbar{display:none}` 无法隐藏 WKWebView 原生滚动指示条 |
| 壳限制 | `webview_flutter_wkwebview:3.17.0` **禁止** `setVerticalScrollBarEnabled`（见启动闪屏 pitfalls §8） |
| 触发页 | Script Detail 丰富化（[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ScriptDetail丰富化-20260708]]）后内容高度超过视口 |

与 Naiioo Tab 根页同类，见 [[cursor-ios-batch-Naiioo-h5滚动条与固定栏对比度-20260708]]。

## 修复（`rvszp_entry.htm`）

### 锁 body · main 内滚

```text
html, body, #rvszp-root → height:100dvh; overflow:hidden; scrollbar-width:none
.c-rvszp-page          → height:100dvh; overflow-y:auto; 隐藏 webkit scrollbar
.c-rvszp-page--fullscreen → overflow:hidden（Welcome/Splash 除外自管）
```

### 子页

| 页 | 类 / id |
|----|---------|
| Script Detail | `c-rvszp-page--script-detail` · `id="rvszp-scroll-main"` |
| Adapt Flow | `c-rvszp-page--adapt` · `id="rvszp-scroll-main"`（去掉 inline `padding-bottom:140px`） |

### 横向区

- `.c-rvszp-entry-row` · `.c-rvszp-overlay-sheet` 补 `scrollbar-width:none` + `::-webkit-scrollbar{display:none}`

## 验收

- [ ] Script Detail / Adapt Flow：无右侧系统滚动条；内容仍可纵向滑动
- [ ] Tab 根页 / Welcome 无回归
- [ ] `verify_h5_welcome_canon` PASS

## 关联

- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §10
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]] §8（3.17 禁壳侧关滚动条）
- 《H5去风味规范》§4 · §7

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
