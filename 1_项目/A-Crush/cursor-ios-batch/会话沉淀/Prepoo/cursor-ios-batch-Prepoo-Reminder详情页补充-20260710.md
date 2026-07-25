# Prepoo · Reminder 详情页 UI 补充

> 日期：2026-07-10  
> 工作区：`/Users/ios-dev/Desktop/Prepoo`  
> 路由：`/app/remind/:id` · `ReminderDetailView.vue`

## 背景

用户反馈 Remind 模块 **Reminder Detail** 页过于简陋：仅展示日期、优先级 tag、备注与两个操作按钮（Mark Done / Snooze 3 Days），下半屏大量留白，信息层次弱。

## 现象（改前）

| 区块 | 问题 |
|------|------|
| 头部 | 标题 + 单行日期 + priority tag，无状态语境 |
| 内容 | 备注裸文本，无卡片容器 |
| 关联 | `linkedItemId` / `linkedListId` / `childId` 数据模型已有但未展示 |
| 操作 | 仅固定「Snooze 3 Days」，无删除、无多档推迟 |
| 视觉 | 与 Remind Home 的 `due-calendar` / `glass-card` 体系脱节 |

## 交付摘要

重写 `h5/src/views/remind/ReminderDetailView.vue`，对齐 **Cool Desk Utility** 玻璃拟态与 Due Notebook 首页组件语言。

### 1. 状态横幅

按到期态动态展示：

- **Overdue**（红）：逾期天数 + 提示文案  
- **Due today**（青）：今日到期强调  
- **Coming up soon**（琥珀）：≤3 天内到期预警  

依赖既有 `isOverdue` / `isDueToday` / `daysUntil`。

### 2. 到期 Hero 卡片（`glass-card due-hero`）

- 左侧复用首页 `due-calendar`（逾期时日期变红）  
- 右侧：完整日期（mono）· 星期 · 倒计时文案（`X days away` / `Due tomorrow` / `N days overdue`）  
- 底部 tags：优先级（high→`tag--danger` / low→`tag--muted`）· 重复规则 · 孩子色点标签  

### 3. 内容区块

| Section | 实现 |
|---------|------|
| **Notes** | `glass-card` 包裹；无备注时斜体占位 |
| **Linked To** | 有 `linkedItemId` 或 `linkedListId` 时展示 `list-row` 可点击跳转 Lists |
| **Details** | 2 列 grid：Created · Repeat · Last Snoozed · Child |

挂载时并行加载：`getChild` · `getItem` · `getList`。

### 4. 操作区

- **Mark Done**（主按钮，逻辑不变）  
- **Snooze until**：Tomorrow / 3 Days / 1 Week 三档 `chip`  
- **Delete Reminder**：`btn--ghost` + confirm → `deleteReminder`  

Snooze 行为：推迟 `dueDate` 并写入 `snoozedUntil = todayKey()`（供 Details 展示；过滤逻辑仍读 `dueDate`）。

## 关键文件

```
Prepoo/h5/src/views/remind/ReminderDetailView.vue   # 本次主改
Prepoo/h5/src/views/remind/RemindHomeView.vue       # due-calendar 视觉参照
Prepoo/h5/src/styles/global.css                     # glass-card / tag / list-row 全局 token
Prepoo/h5/src/types/index.ts                        # Reminder 字段（linked* / snoozedUntil）
Prepoo/h5/src/services/storage.ts                     # getChild/getItem/getList/deleteReminder
```

## 设计决策

- **不新增路由**：无独立 Edit 页，保持 v1 范围；创建仍走 `/app/remind/new`  
- **scoped CSS 为主**：详情页专属样式（`status-banner` / `due-hero` / `detail-grid`）放组件内，复用 global token  
- **英文 UI**：与 PRODUCT.md §3 一致，文案全英文  

## 未做 / 后续可选

- [ ] Reminder Editor 支持编辑已有记录（`/app/remind/:id/edit`）  
- [ ] `snoozedUntil` 参与 Remind Home 过滤（当前仅元数据展示）  
- [ ] 完成态详情页（`completedAt` 只读回顾 UI）  

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
