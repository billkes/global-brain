# Rolioo · H5 UI 交互 · 深色对比度 · Run detail 日志布局

> 2026-07-15 · 活跃包 · `h5_swift_shell` · `output/Rolioo-Swift/Rolioo` · batch B0714-03

## 诉求

1. **全项目按钮**：统一点击按压过渡动画（game-pop 风格）。
2. **Compare 页深色模式**：Run A/B 卡片、汇总条、Key Stats 文字对比度不足，几乎不可读。
3. **Run detail · Path / Challenge log**：条目左右贴边拥挤；log 容器有 `max-height` + 内部滚动，需改为整页滚动。

## 1. 按钮点击交互动画

### 方案

新建 `h5/src/styles/button-interactions.css`，在 `main.ts` 于 `preview-tabs.css` **之后**引入；只补缺失交互，不覆盖已有 `:active`。

### 覆盖控件

| 类型 | 类名 | 效果 |
|------|------|------|
| Game-pop | `pick-card`、`ix-choice`、`moment-btn` | 位移 + 阴影收缩 |
| Scale | `run-detail-tab`、`segment button` | 轻微缩放 |
| Card press | `pair-card`、`timeline-item .timeline-card` | 位移 + 阴影 |
| 其它 | `settings-item`、`cta-link`、`verdict-btn` 等 | 微缩放 / 透明度 |

`prefers-reduced-motion: reduce` 时改为透明度反馈，不做位移。

## 2. Compare 深色模式对比度

### 根因

深色模式下 `--dnmrl-fg` 变为浅色（`#FFEDD5`），但 Compare 的 Run A/B 卡片、汇总条、Key Stats **仍用浅色背景**（`--dnmrl-compare-a/b` 未随深色变暗），导致浅字 + 浅底。

### 修复

在 `global.css` 新增 **浅底专用 token**（深色模式下仍保持深色文字）：

- `--dnmrl-on-light-fg` / `--dnmrl-on-light-muted`
- `--dnmrl-on-light-accent-a` / `--dnmrl-on-light-accent-b`
- `--dnmrl-compare-tally-from/to`、`--dnmrl-compare-panel`、`--dnmrl-compare-header-from`
- 深色模式 `--dnmrl-section-label` 提亮为 `#A8A29E`

改动文件：`global.css`、`ListView.vue`、`preview-tabs.css`（pick-card / compare-header）。

### 可提纯（暂留会话）

H5 深色模式下若保留浅色功能面板，**勿用全局 `--fg`**，应单独 `--on-light-*` token — 待 ≥2 包复现再写 `2_领域/` pitfalls。

## 3. Run detail · Path / Challenge log

### 问题

- `.run-detail-scroll-panel`：`max-height: min(62vh, 520px)` + flex 列 → 嵌套滚动。
- `.path-log-list--panel` / `.audience-log-list--panel`：`overflow-y: auto`。
- 列表水平 `padding` 仅 12px，白卡片贴 beige 容器边。

### 修复

| 文件 | 改动 |
|------|------|
| `preview-tabs.css` | 移除 scroll-panel 高度限制与 list 内部 overflow |
| `run-detail-game.css` | list 内边距 `12px 16px`；scroll-panel 卡片左右 16px；标题区对齐 |

整页滚动由既有 `.page-shell.subpage-shell { overflow-y: auto }` 承担。

## 同线程前序（已交付，详见其它会话）

- Run detail 三 Tab（Overview / Path / Social）、游戏风样式、`run-detail-game.css`
- Seed 配图 bootstrap（`SEED_DATA_VERSION=2`）、Swift Bridge 编译修复
- 详见 [[Rolioo/h5-shell-pipeline-Rolioo-预览抄版根除-20260714]] 等

## 关键路径

| 用途 | 路径 |
|------|------|
| 按钮交互 | `h5/src/styles/button-interactions.css` |
| 主题 token | `h5/src/styles/global.css` |
| Compare | `h5/src/views/ListView.vue` |
| Run detail | `h5/src/views/BoardDetailView.vue` |
| 详情游戏风 / log | `h5/src/styles/run-detail-game.css` |
| Tab 页共用 | `h5/src/styles/preview-tabs.css` |

## 验证

```bash
cd output/Rolioo-Swift/Rolioo/h5 && npm run build
# 模拟器：深色模式 Compare 页 — 分数/汇总/Key Stats 可读
# Run detail Path / Social — 无嵌套滚动条，log 左右有间距
# 各页按钮按压有反馈
```

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Rolioo]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
