# Yeario — LaunchPlaceholder 缩小 · logo 对齐 AppIcon

> 日期：2026-07-17  
> 包：`output/Yeario-Swift/Yeario`

## 问题

1. Launch logo 出现**一大一小两个橙点**（环上一点 + 中心一点），与 AppIcon（仅环上一点）不一致  
2. Launch 文案「Yeario」+ tagline 与 logo 整体偏大

## 修复

- 重生 Launch v3：三环 + **单一**橙点（2 点钟位）· 无中心填充  
- 品牌块明显缩小（约屏高 20–25%）  
- cover crop → **1125×2436** · pngquant ≈211KB  
- 写入：`Assets.xcassets/LaunchPlaceholder` · `design_assets/boot-brand/`（含 agent 母版）

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]]
- 关联：[[_cross/h5-shell-pipeline-Yeario-Peopio-编组AHB-20260717]]
