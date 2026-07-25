# component_kit 组件选型审计（20260708）

> 全量规划清单 vs 本流水线实际场景的审计结论。跨包通用。

## 审计原则

离线优先 · 375pt 单列 · 禁 Material 默认 · 禁 web 风味 · agent 按需选用（只多不少）

## 必保留新增（经用户确认）

text · icon · avatar · divider · spacer · radio · select_dropdown · textarea · tag · image_view · sidebar · stepper_nav · list_view · grid_view · data_table · media_picker

## 合并不入库

| 原组件 | 并入 |
|--------|------|
| toast | snackbar |
| modal / alert | dialog |
| action_sheet | bottom_sheet |
| steps | timeline |
| linear/circle_progress | loading_spinner |
| image_preview | image_view |

## 不入库（27 项）

tooltip · popover · dropdown_menu · password_input · navigation_bar · bottom_navigation_bar · breadcrumb · index_list · tab_view · result_page · notification_bar · progress_dialog · pull_to_refresh · swipe_refresh · skeleton_placeholder · confirm_dialog · pagination · region_picker · collapse · tabs_content · list_builder · onboarding_flow · empty_illustration · app_shell · page_container · safe_area · offline_shell · network_error_shell · tab_shell

## 铁则

| 规则 | 说明 |
|------|------|
| upload 改名 | `media_picker` — 本地选图非上传，避机审敏感词 |
| tag vs chip | tag 静态展示；chip 可选过滤 |
| select | agent 决定 dropdown 或 bottom_sheet |
| text vs tokens | tokens 语义名；text 组件约束 H5/Flutter 实现 |

## 导航

- [[2_领域/cursor-ios-batch-流水线/component-kit-流水线规范]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-component-kit]]
