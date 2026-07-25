# Stoioo · Split Compare 美化 + 滚动条去风味（20260708）

> 路由 `#/split?left=&right=` · S13 · `renderSplit()` · monetization gate 80 coins

## 背景

Split Compare 原实现仅两列标题 + `8p · 8 nodes`，锁定态整屏 scrim 压字；用户要求页面美化 + 精美双列预览，并注意横纵滚动条风味。

## 1. 页面与预览美化

| 区域 | 改动 |
|------|------|
| Intro | `c-rvszp-split-intro`：Split stage + 一句 lead + 剧本 A vs B 摘要 |
| 解锁对比 | intro 内 pills：人数 / 场景数 / 总时长 |
| 舞台 | `split-stage` 双列 + 中线 `rvszp-mark-split` |
| 单列预览 | left rail · lane A/B · tone kicker · pills · 前 4 条 flow-row |
| 锁定 | 预览 blur；底部独立 **gate 卡片**（非 scrim 叠字） |
| Helper | `splitColHtml()` · `splitCompareTitles()` · `splitTemplateFor()` |

## 2. 滚动条去风味（横纵）

接续 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-子页风味滚动条去风味-20260708]]：

| 项 | 做法 |
|----|------|
| 主滚动 | `main#rvszp-scroll-main.c-rvszp-page--split` 内滚，禁 body 滚 |
| 纵向 | `overscroll-behavior-y: contain`；`padding-bottom` + safe-area |
| 横向 | stage/cols/col/intro：`max-width:100%` · `min-width:0` · `overflow-x:hidden` |
| 窄列 flow | meta 取消 `nowrap`；flow-body 可 wrap，防撑出横条 |
| 嵌套 | stage **不**再设纵向 scroll；单一主容器 |

## 产出

| 文件 | 要点 |
|------|------|
| `Stoioo/assets/rvszp_vault/rvszp_entry.htm` | CSS `c-rvszp-split-*` · `renderSplit()` · helpers |
| 逻辑不变 | `splitUnlocked` · `unlock-split` · 80 coins · `split-nav` |

## 验收

- [ ] 锁定：blur 预览 + gate 不挡列标题可读性
- [ ] 解锁：双列 flow 预览 + 对比 pills
- [ ] 无 iOS 系统横/纵滚动条；内容可 `#rvszp-scroll-main` 纵向滑
- [ ] `<390pt` 单列堆叠无横向溢出

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-子页风味滚动条去风味-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Snackbar-HUD差异化-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §10
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
