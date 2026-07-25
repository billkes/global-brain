# Pawioo · Reference 视觉修复与深浅色全栈适配

> 日期：20260707 · 活跃包 · `h5_shell`

## 背景

用户反馈 Reference 页列表行宽度参差、系统蓝字；Welcome 在深浅模式下部分元素未适配。扩展为全 19 路由 + Flutter 壳 + 审计流水线补项。

## 问题根因

| 层级 | 问题 |
|------|------|
| Token | `@media (prefers-color-scheme: dark)` 仅覆写 ~8 个变量；hero/export/chart 硬编码 |
| 组件 | Welcome hero 渐变 + legal-link 用 primary；disabled 按钮误用 chip-disabled |
| 页面 | Reference 用 cell-row 非蓝图双列 hex；button 未 `width:100%` |
| 壳 | `SystemUiOverlayStyle.light` 全局固定 |
| 流水线 | audit 18/18 PASS 但无 dark/contrast 检查 |

## 实施摘要

### H5 CSS（`paaow_baseline.css`）

- 补全 `--paaow-hero-*`、`--paaow-export-*`、`--paaow-chart-*`、`--paaow-parallax-opacity`、`--paaow-veil-*`
- dark hero：`#1A1410 → #3D3028`；cutout overlay 10%
- `.u-paaow-cell-row` 全宽 + 主题色 reset
- `.c-paaow-hero-page`、`.u-paaow-tap-primary--hero`、kit class 替代 inline style

### H5 JS

- `themeTokens()` → `renderExportCard()` / `buildPieSvg()` 读 CSS 变量
- `renderReference`：双列 hex + 物种 icon + chip 分组
- Welcome/Splash/Legal/Store/Export 等清 inline style
- `matchMedia` 监听深浅切换刷新 export/pie

### Flutter 壳

- `themeMode: system`；状态栏随 brightness
- Launch veil dark：`#1A1410`

### 审计

- 新增 audit-extra-10 ~ 16（token、grep、Welcome 对比度、dark chip、export、状态栏、饼图）

## Git 提交（Pawioo-Flutter / master）

| SHA | 说明 |
|-----|------|
| 3573523 | feat: 深浅色 token + SVG 主题化 |
| 1a6ba1c | fix: Reference hex + 全路由深浅色 |
| bf01401 | fix: shell 状态栏 + Launch veil |
| 32112b3 | fix: entry 挂载 legal bundled |
| 0c3c869 | docs: 审计计划 audit-extra-10~16 |
| 1e9ab74 | feat: paaow_legal_bundled.js |

## 验收清单

- [ ] 系统 Light/Dark 切换 Welcome：链接可读、按钮语义一致
- [ ] Reference：双列 hex、chip 分组
- [ ] Export 预览：dark 底 `#1A1410`
- [ ] Household 饼图：空态/切片随主题
- [ ] 状态栏：浅底深字 / 深底浅字

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
