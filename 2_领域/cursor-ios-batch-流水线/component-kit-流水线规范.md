# component_kit 流水线规范（20260708）

> 全局组件知识集合嵌入 P1 文档流。完整计划见仓库 `cursor-ios-batch/组件集合流水线改造计划.md`。

## 三层架构

| 层 | 路径 | 职责 |
|----|------|------|
| A | `data/static/component_kit/` | 跨包组件知识（无代码） |
| B | 视觉蓝图 §Component Selection + §Package Token Overrides | 本包选用 + 尺寸 token |
| C | 产包计划 §2.x | baseline → 组件 → 屏幕 |

## 与 V2 蓝图分工

- **保留** Overlay & Feedback、Export Card、IAP Store、Welcome Canon 等 V2 深度章节
- **替换** Shared Component Whitelist → Selection（选用）+ Overrides（尺寸）
- **禁止** 用 Selection 替代 Export / IAP / Welcome 场景规格

## 与 H5 Kit 十一维分工

| 负责方 | 内容 |
|--------|------|
| component_kit | 语义、状态机、去风味、禁裸标签 |
| kit 8 维 | BEM、atom 词根、JS namespace、动效抽卡 |

## RESET 分层

| 文件 | H5 | Flutter |
|------|-----|---------|
| baseline.md | tap-highlight、scrollbar、safe-area | ThemeData、splash 禁用 |
| tokens.md | 语义名 | 色值在视觉锁 |
| primitives/*.md | 组件 appearance | 禁 Material 默认 |

## 已入库（56 组件，20260708）

### primitives（17+4 合并）
button · input · chip · card · snackbar(+toast) · dialog(+modal/alert) ·
bottom_sheet(+action_sheet) · checkbox · badge · switch · stepper · text ·
icon · avatar · divider · spacer · radio · select_dropdown · textarea ·
tag · image_view(+image_preview)

### navigation（7）
app_bar · tab_bar · search_bar · drawer · page_indicator · sidebar · stepper_nav

### feedback（5）
empty_state · loading_spinner(+linear/circle_progress) · processing_barrier ·
error_state · skeleton

### data_display（12+2 合并）
list_row · masonry_grid · color_dot · timeline(+steps) · expansion_tile ·
date_picker · time_picker · count_down · carousel · rate · list_view ·
grid_view · data_table · media_picker（原 upload 改名）

### patterns（7）
export_card_builder · gem_store_layout · welcome_gate · form_builder ·
filter_panel · settings_list · profile_header

### shell（6，h5_shell 专用）
webview_host · bridge_toast · launch_veil · legal_modal · keyboard_avoiding ·
permission_gate

## 不入库（27 项）
见仓库 `component_kit/README.md` §「不入库组件」。

## Gate（Designer / Plan）

- §Component Selection 非空，id 须在 kit 存在
- §Package Token Overrides 含 height/token 列
- 产包计划 §2.x Component & Baseline Implementation Order
- **Selection Plan Gate**（`selection_gate.py`）：蓝图 = 视觉锁 = Overrides = §2.x；功能必选组件 — 见 [[selection-plan-gate-规范-20260708]]

## 试点

- Flutter：**Prepoo** — `docs/examples/Prepoo-component-kit-pilot.md`
- H5 对照：Pawioo 复盘（不重跑）

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[cursor-ios-batch-视觉蓝图深度模板-v2]]
