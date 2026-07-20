# Reviio-Swift — CADENCE 切换失效修复与 HabitForm 美化（20260720）

> 工作区：`Reviio-Swift/Reviio/h5/`（h5_shell 风格，前缀 `wykna`，设计系统 `c-wykna-*`）
> 变更文件：`h5/src/components/HabitForm.vue`（New Habit / Habit 编辑共用）

## 摘要

New Habit 页 CADENCE 分段控件点击「Every day / Weekly target」切换时**激活样式不生效**（橙色高亮不出现）。根因是 CSS 特异度：`.cadence-seg button`（0,1,1）压过 `.cadence-seg--on`（0,1,0），激活背景永远被基态覆盖。修复特异度并顺带美化整表单（分段控件、色板、图标格、步进器）。

---

## 1. 根因：CSS 特异度倒挂（核心 pitfall）

分段/选项类控件常见写法：

```css
.cadence-seg button { background: var(--wykna-card); }  /* 特异度 0,1,1 */
.cadence-seg--on   { background: var(--wykna-primary); } /* 特异度 0,1,0 —— 输！ */
```

`元素+类` 选择器（0,1,1）**永远压过**单个修饰类（0,1,0），所以 `--on` 的背景根本不落地，切换看不出变化。JS 状态其实已切换（class 有加上），纯 CSS 问题。

**修复**：让激活选择器至少与基态同级或更高。

```css
/* Higher specificity than `.cadence-seg button` so the active state wins. */
.cadence-seg button.cadence-seg--on {
  background: var(--wykna-primary);
  color: var(--wykna-on-primary);
  box-shadow: var(--shadow-sm);
}
```

> 通用规律：给容器内**裸标签**设基态样式（`.parent button {}`）后，其修饰态若只用单类（`.modifier {}`）必被压。修饰态要写成 `.parent tag.modifier` 或 `.parent .modifier`（后者需保证结构层级 ≥）。避免 `!important`。

---

## 2. 顺带美化（同文件 `<style scoped>`）

| 区域 | 变更 |
|------|------|
| Cadence 分段控件 | 改 pill 容器（`padding:4px` + `gap` + `muted` 底），激活块橙底 + `--shadow-sm` + `transition`；圆角内收 |
| Weekly target 步进器 | 卡片化容器，`±` 按钮主题色 + 按压 `scale(0.92)`；数字 `tabular-nums`；出现时 `u-target-in` 淡入 |
| Colour 色板 | 选中态 `scale(1.08)` + 双环描边（sheet 底环 + foreground 外环）+ 白色 `::after` 对勾；按压缩放 |
| Icon 图标格 | 选中态描边加粗 + `currentColor` 10% 淡底 + `--shadow-sm`；按压反馈 |

均复用 `--wykna-*` token 与 `--shadow-*`，未新增裸标签样式，符合 h5 去风味铁律（`c-wykna-*` kit + baseline reset 未动）。

---

## 3. 验收

- `ReadLints` 无报错。
- 切换 CADENCE 两项，激活项立即橙色高亮；选 Weekly target 时步进器淡入。

---

## 关键路径索引

| 功能 | 路径 |
|------|------|
| 表单组件 | `h5/src/components/HabitForm.vue` |
| 入口页 | `h5/src/views/HabitNewView.vue` |
| Kit / token | `h5/src/styles/kit.css`（`.c-wykna-label` 等） |

---

## 导航

- 上级：[[1_项目/Reviio-Swift/_sessions/索引-Reviio]]
- 领域：[[2_领域/UI-设计系统/MOC-UI-设计系统]] — CSS 特异度倒挂（分段控件激活态失效）
