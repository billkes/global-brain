# Naiioo — Wheel Salon 多选 Bug 修复与弹窗美化（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · Save Reference / Create Session 共用 `openWheelSheet`

## 背景

Save Reference 页点击 Salon Tag → 底部 sheet「Pick salon」一打开即出现 **3～5 项同时高亮**（对角线 pattern），背景仍显示「No salon selected」。用户确认是否为 bug。

## 根因

`openWheelSheet` 对每个 `SALON_TAGS` 项建一列，列内再重复渲染完整列表；初始 active 条件为 `i === idx`（行号 = 列号），导致 **每列一项** 共 N 项同时带 `c-zsnar-wheel__item--active`。

逻辑层 `selected = items[0]` 只认第一项，与视觉多选不一致；`submitSaveRef` 还在未选时静默 fallback `SALON_TAGS[0]`。

## 修复

| 项 | 做法 |
|----|------|
| 布局 | 单列 wheel，每项只渲染一次 |
| 初始态 | 无已选 salon 时 **0 项高亮**，Confirm `disabled` |
| 交互 | 点选一项 → 唯一 active → 启用 Confirm |
| 保存 | `submitSaveRef` 校验 `saveDraft.salon`，未选提示 `Pick a salon tag to save.` |
| 复开 | 若 draft 已有值，预高亮并 scroll 居中 |

## 美化（对齐 Filter / Store sheet）

- `c-zsnar-modal-scrim--wheel` + `c-zsnar-sheet--wheel`（底部 sheet、绿色径向渐变、细边框）
- 标题 + 副标题（Salon Tag / Appointment Slot / Shade Pick）
- `c-zsnar-wheel__frame` + 上下渐变遮罩 + 居中 `c-zsnar-wheel__band` 选中带
- 未选中项 `opacity: 0.5`；选中项 primary 色加粗略放大
- 删除旧多列 wheel CSS 重复块

## 改动文件

| 文件 | 改动 |
|------|------|
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | `openWheelSheet`、`submitSaveRef` |
| `assets/zsnar_vault/zsnar_panels/zsnar_render.js` | 同上（双文件同步） |
| `assets/zsnar_vault/zsnar_baseline.css` | wheel sheet / frame / band / item 样式 |

## 验收

1. Save Reference → Salon Tag：打开无预选、无对角线多选
2. 点一项 → 仅一项绿色高亮 → Confirm 可点 → 回填表单
3. 未选 salon 直接 Save → snack 拦截，不写入默认 salon
4. Create Session 的 salon / slot / shade wheel 同逻辑

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
