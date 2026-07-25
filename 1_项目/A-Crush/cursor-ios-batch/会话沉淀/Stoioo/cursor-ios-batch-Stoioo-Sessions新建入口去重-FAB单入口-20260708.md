# Stoioo：Sessions 新建入口去重（FAB 单入口 · 方案 A）（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · S08 Sessions Tab · `navigation/app_bar`

## 现象

有 session 数据时，AppBar 右侧 **timer** 与右下角 **FAB** 均跳转 `#/sessions/new`，同 icon、同逻辑，重复入口。

## 根因

[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions列表美化与AppBar-FAB-20260708]] 中先修 `header__actions` 恢复 trailing timer，再加 FAB，未做互斥。

## 修复（方案 A）

**`renderSessions()`**

| 状态 | 新建入口 |
|------|----------|
| 有数据 | 仅 **FAB**（`sessionFabHtml()`）；AppBar **`settings` only**，无 `trailing` timer |
| 空态 | 无 FAB；内容区 `Plan Your First Night` pill |
| 骨架屏 | AppBar settings only（与有数据态一致） |

## 组件规范

`navigation/app_bar.md` §Tab 根 · Sessions 已改为：有数据 FAB 新建，禁 header timer 重复。

## 反模式

- 同路由、同 icon 的 header action + FAB 并存
- 空态同时 FAB + 内容区 CTA（双新建）

## 验收

- 有列表：header 仅 settings + 右下 FAB
- 空列表：无 FAB，有 Plan Your First Night

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions列表美化与AppBar-FAB-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
