# Temioo Phase1 前缀对齐踩坑

> 日期：2026-07-06  
> 包：Temioo (`output/Temioo-Flutter/Temioo/`)

## 现象

Phase1 交付物（功能文档 / 视觉锁 / 产包计划）曾写入错误前缀 `tfld` 与 `assets/img_fld_lane_pg/`，与 `本包代码组合.json` / `本包维度锁.json` 权威值 `tciz`、`assets/img_ciz_lane_pg/` 不一致。

## 根因

PM Agent 从同批其它包或旧会话模板复制路径，未以当前 workspace 的 `DART_CODE_PREFIX=tciz` 与 `assetRoots` 为唯一来源。

## 修复

Plan gate 前自检：`grep tfld\|fld_lane` 工作区应为 0；`本包登记信息.json` 的 `codeAntiCorrelation.dartCodePrefix` 须与 `本包代码组合.json` 一致。

## 关联

- 维度锁 assetRoots 优先于 `.cursor/rules/programming-style.mdc` 中的泛化 `assets/img/` 示例
- 命名 insert token 为 `ciz`（`variableMiddleInsert`），非 `fld`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
- [[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
