# Yeario — 每日灵魂提问选题 · brief · 台账分化

> 日期：2026-07-17  
> 包：`output/Yeario-Swift/Yeario` · batch TEST-0717 · `h5_swift_shell`  
> 全称：Yeario - Soul & Ask · 商品码 Yearn00 · 主题号 B0717-02

## 背景

非游戏向选题漏斗中选定「每日一问日记」，后更名为 **每日灵魂提问**：每天一道灵魂提问 → 积成可导出的 365 天灵魂问答年鉴。

## 完成摘要

| 项 | 结果 |
|----|------|
| 设计方案 + 功能预览 HTML | ✅ 5 Tab · localStorage 原型；文件名已统一为「每日灵魂提问」 |
| `task.csv` 入账 | ✅ `task-add` / compose-theme；英国人 · 元音桥接 · GetX+MVVM |
| 核心场景 | 睡前完成一道灵魂提问 |
| 本地功能 | 按日周期积成可导出灵魂问答年鉴 |
| Kit 与 Peopio 撞同 | ✅ 十一维全部拉开（见跨包笔记） |
| 拓扑 | T8_reminder_ring（≠ Peopio T4） |

## Kit 终态（相对 Peopio 全 DIFF）

| 维 | Yeario |
|----|--------|
| kitAtomSet | action/field/tag/tile/topbar/dialog |
| kitCssMethodology | BEM |
| kitAtomGranularity | mid-level-14 |
| kitDomShape | text-only |
| kitJsPattern | module-iife |
| kitJsNamespace | {Prefix}.notify.* |
| kitStorageAdapter | wrapper-store |
| kitMotionApproach | css-only-active |
| h5StateModel | observable-signals |
| h5RouterPattern | single-page-panels |
| h5ScreenPattern | component-instance |

Bridge 七维与 Peopio 相同（Swift 单卡池，预期行为）。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]]
- 跨包：[[_cross/h5-shell-pipeline-TEST0717-选题与Bridge单卡台账-20260717]]
