# Mockoo 底栏凹槽滑动 TabBar 会话

> 2026-07-10 · h5_swift_shell · Vue3 TabBar · GSAP · 活跃批次 task.csv

## 背景

Mockoo H5 需实现参考图底部导航：**白条 + 中心半圆凹槽 + 浮起 FAB**；后演进为 **凸起随激活 Tab 横向滑动**。用户多次反馈「未实现 / 与周围突兀」。

## 交付

| 项 | 路径 / 说明 |
|----|-------------|
| TabBar 组件 | `Mockoo-Swift/Mockoo/h5/src/components/TabBar.vue` |
| 布局 | `MainLayout.vue` — TabBar 为 flex 末子项，非 fixed |
| 滚动留白 | `global.css` — `--tab-height: 116px` |
| iOS 包 | `npm run build:ios` → `ios/Mockoo/Mockoo.html` |

## 迭代结论

### 1. fixed 在 overflow:hidden 内被裁切

**现象**：`position: fixed; bottom: 0` 的底栏在 `app-shell { overflow: hidden }` 内，WKWebView / 模拟器上凹槽与 FAB 不可见或错位。

**修复**：改 **flex 底栏**（同 Prepoo `TabBar`）：`flex-shrink: 0` + `padding-top` 预留 FAB 浮起高度；`page-scroll` 用 `--tab-height` 留白。

### 2. 凸起随激活 Tab 滑动

**需求**：四 Tab 等宽 `Atlas · People · Match · Ribbon`；激活项图标在浮钮上，未激活项在条内 icon+label。

**实现**：
- 各 Tab `router-link` + `ref` 测中心 x
- GSAP `power3.inOut` 动画 `notch.center`（像素）
- FAB `left` + SVG 路径 `d` 共用同一中心点

### 3. 激活视觉突兀 — 分层圆垫片问题

**现象**：白条上叠 **渐变圆 `.dock__notch`** + 强阴影 FAB，像硬贴两层，无 G2 过渡。

**修复**：
- **去掉**独立渐变圆垫片
- **单条动态 SVG path**：顶边 cubic 贝塞尔上拱（`PEAK = -30`），凹槽与白条一体；拱起区透明透出 `VitrineBg`
- FAB 缩小至 **56px**、阴影减弱、**4px 白边**与条体衔接
- Match 激活：铜金渐变；其余：薄荷渐变

### 关键 path 生成（viewBox `0 -36 390 108`）

```text
M 0 24 → 圆角 → H (cx-wing) → C 肩曲线 → (cx, PEAK) → C 对称 → 圆角 → V 72 → Z
```

`cx = (centerPx / surfaceWidth) * 390`，随 Tab 切换更新。

## 仍待（非本会话）

- People / Ribbon 首页 Hero 对齐 Match/Atlas
- Bridge 相册/相机、真机 IAP、git init
- Final Gate 去风味审计

## 复用要点（→ 领域 pitfalls §16）

| 勿 | 宜 |
|----|-----|
| fixed 底栏放在 `overflow:hidden` 壳内 | flex 末子项 + `--tab-height` |
| 圆 div 模拟凹槽 | 动态 SVG path 一体曲线 |
| 固定中心 FAB | GSAP 同步 path + FAB `left` |
| 强 glow 阴影 | 轻 `drop-shadow` + 克制 FAB shadow |

## 导航

- [[索引-Mockoo]]
- [[MOC-cursor-ios-batch]]
- [[h5-webview-safe-area与内购滚动-pitfalls-20260707]] §16
