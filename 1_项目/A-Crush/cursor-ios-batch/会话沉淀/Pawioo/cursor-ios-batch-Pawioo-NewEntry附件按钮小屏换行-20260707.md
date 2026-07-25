# Pawioo · New Entry 附件按钮小屏换行

> 日期：20260707 · 活跃包 · `h5_shell` · 工作区 `output/Pawioo-Flutter/Pawioo/`

## 背景

New Entry（`#/journal/edit`）在窄屏 Simulator 上出现**整页横向滚动**；NOTES & ATTACHMENTS 区 Camera / Gallery / Record 三钮挤在一行溢出。

## 问题根因

| 项 | 说明 |
|----|------|
| **现象** | 小屏可左右拖动弹窗/页面 |
| **根因** | `.c-paaow-form-media-row--attach` 使用 `grid-template-columns: 1fr 1fr 1fr` 固定三列；`.u-paaow-tap-secondary` 带 `width: 100%` + 图标文案，列宽不足时撑破容器 |
| **对比** | 同页 Category / Soothing chips 已用 `flex-wrap: wrap`，附件行未对齐 |

## 修复

### 文件

`assets/paaow_vault/paaow_baseline.css`

### 方案

```css
.c-paaow-form-media-row--attach {
  display: flex;
  flex-wrap: wrap;
}
/* Camera / Gallery：各约 50% 宽 */
/* Record：flex 1 1 100% 独占下一行 */
```

- 子按钮 `width: auto; min-width: 0; max-width: 100%` 覆盖全局 secondary 的 `width: 100%`
- 录音 danger 态沿用 `flex: 1 1 100%`（替代原 `grid-column: 1 / -1`）

## 同会话其他操作（无代码）

| 项 | 说明 |
|----|------|
| 远程仓库 | `origin` 改为 `https://codeup.aliyun.com/.../linlin/Pawioo-H5.git` |
| 推送 | `master` 已推 Codeup（先 Flutter 后 H5 路径） |

## 验证清单

- [ ] iPhone SE / 窄屏 New Entry 无横向滚动
- [ ] Camera + Gallery 同行，Record 次行全宽
- [ ] 录音 danger 态 Record 仍全宽

## 关联领域笔记

- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §11

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
