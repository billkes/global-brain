# Stoioo — Welcome 空间分配与 hero 展现续改（2026-07-08）

> 活跃包 · `h5_shell` · 承接 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]] 验收反馈。

## 背景

Welcome 首轮美化后仍有三处布局问题：卡片底部内留白、hero 与卡片叠压偏挤、整页头重脚轻（卡片与 CTA 间大块空白）。

## 问题与修复

| 轮次 | 现象 | 根因 | 修复 |
|------|------|------|------|
| 1 | 卡片底部大片空白 | `flex:1` 撑满 hero–CTA 区间 | 改 `flex:0 0 auto`，卡片随内容高度 |
| 2 | hero 过宽扁、花卉裁切多 | 满宽 hex + `saturate(0.6)` | 收窄居中 hex（`72vw/300px`）、瘦 clip-path、`object-position:center 32%`；去掉内描边 `::after` |
| 3 | 上挤下空 | hero 与 card `-16px` 叠压；内容贴顶 | 取消叠压；hero `margin:auto` + card `margin-bottom:auto` 垂直居中；安全区改页面 `padding-top` |
| 4 | 卡片内区块挤 | 区段间距不足 | padding `24×20`；tagline/trust/legal 用 `space-lg`；checkbox 与协议文加 `padding-top` |

## hero-hex-brand 表达（保持视觉锁）

- 仍用 hex `clip-path`，非整屏横幅
- `width:min(72vw,300px)` 水平居中
- `height:calc(28vh - safe-top)`，`max-height:240px`
- 卡片 `margin-top:space-lg`（正间距，不叠压）

## 改动文件

- `assets/rvszp_vault/rvszp_entry.htm` — Welcome CSS only（零新增文案）

## 验收

- [x] `verify_h5_welcome_canon` PASS
- [ ] 卡片底无内留白；hero 与 card 有呼吸间距；CTA 上方空白均分
- [ ] 浅色 hero floral 居中展示

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome-checkbox对齐-20260708]]
- [[2_领域/cursor-ios-batch-流水线/welcome-gate-canon-20260707]] §复盘 fix 勿照抄他包

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
