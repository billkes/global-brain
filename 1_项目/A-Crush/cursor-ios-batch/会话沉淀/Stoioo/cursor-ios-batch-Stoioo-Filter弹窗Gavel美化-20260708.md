# Stoioo · Filter 弹窗 Gavel Filter Panel 美化与交互修复（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · 组件 `patterns/filter_panel` · 路由 `#/filter`

## 1. 视觉美化（Gavel Filter Panel）

Filter scripts 弹窗原状：居中白盒 + sheet handle 混搭、inline style、chip 横向挤排、日期 placeholder、Reset/Apply 竖排。

- 居中 **`c-rvszp-filter-card`** + 左绿 rail（auction HUD / panel-card 语言）
- 头部 kicker + 标题 + 副标题 + 圆形 close
- 活跃筛选 pill 摘要
- 人数 **5 列 grid tile**（`data-action="filter-pc"`）
- 日期 **field tile**（From/To + dashed 空态 + `formatIsoDateEnglish`）
- 日历 `pickDate` 复用 filter-card 紧凑变体

## 2. 交互修复（真机验收）

| 现象 | 根因 | 修复 |
|------|------|------|
| 点 X 无法关闭 | `filter-card` 上 `stopPropagation` 阻断 `#root` **bubble** 委托 | `bindActions` 改 **capture: true** |
| Reset 难按 | `press-btn--ghost` 无 min-height/padding | 改 **secondary**，`.filter-actions` 内 flex 38% + min-height 48px |

> 机制见 [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §2；Stoioo 采用 capture 替代方案，保留 panel stopPropagation 防点卡片空白误关 backdrop。

## 产出

- `Stoioo/assets/rvszp_vault/rvszp_entry.htm`
- `data/static/component_kit/patterns/filter_panel.md` §`gavel_dialog`

## 验收

- [x] Gavel 弹窗视觉（无 sheet handle）
- [ ] X / 遮罩 / Apply 关闭；Reset 清空并好点
- [ ] 人数、日期 field 正常

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- 领域：[[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §2
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-复盘fix勿照抄他包-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
