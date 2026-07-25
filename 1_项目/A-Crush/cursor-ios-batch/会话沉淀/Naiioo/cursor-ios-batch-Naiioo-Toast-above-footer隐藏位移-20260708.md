# Naiioo — Toast above-footer 隐藏位移续修（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · 续 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Toast自动关闭修复-20260708]]

## 背景

首次修复后 Settings 内购失败 Toast 可正常消失，但 Inspiration 详情页 Pin/Unpin（`Pinned to Highlights.`）Toast 仍卡在底部。

## 问题诊断

| 项 | 说明 |
|----|------|
| **现象** | 详情页底部固定栏上方弹出 Toast，约 3.2s 后仍整条可见 |
| **JS** | `showSnack()` 检测 `.c-zsnar-footer-pinned` 后加 `c-zsnar-snack--above-footer`；`setTimeout` 正常移除 `--visible` |
| **根因** | `--above-footer` 仅改 `bottom` 为 `footer-pinned-h-tall`（104px），隐藏 `transform` 仍按 `tabbar-h`（56px）计算，位移少约 48px |

## 修复

**文件**：`Naiioo/assets/zsnar_vault/zsnar_baseline.css`

用局部变量 `--zsnar-snack-anchor` 统一 `bottom` 与隐藏位移：

```css
.c-zsnar-snack {
  --zsnar-snack-anchor: var(--zsnar-tabbar-h);
  bottom: calc(var(--zsnar-snack-anchor) + var(--safe-bottom) + 12px);
  transform: translateY(calc(100% + var(--zsnar-snack-anchor) + var(--safe-bottom) + 28px));
}
.c-zsnar-snack--above-footer {
  --zsnar-snack-anchor: var(--zsnar-footer-pinned-h-tall);
}
```

## 关联触发

- `togglePin()` → `showSnack('Pinned to Highlights.')` + `router.dispatch()`
- 详情页 footer：`c-zsnar-footer-pinned c-zsnar-footer-pinned--tall`

## 验证

1. Inspiration 详情页 → Pin / Unpin
2. Toast 约 3.2s 后应完全滑出屏幕，无底部残留

## 跨包提示

h5_shell 凡有 `footer-pinned` + portal snack 的包，显示锚点与隐藏位移须共用同一 token，勿只改 `bottom`。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 前序：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Toast自动关闭修复-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
