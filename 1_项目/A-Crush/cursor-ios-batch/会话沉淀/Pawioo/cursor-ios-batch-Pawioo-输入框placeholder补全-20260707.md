# Pawioo · 输入框 placeholder 补全

> 2026-07-07 · 活跃包 · `output/Pawioo-Flutter/Pawioo/`

## 背景

Simulator 验收 New Entry 页：Memo 文本域空态无任何提示，用户不知该输入什么。要求排查其他页面同类问题。

## 根因

- `paaow_baseline.css` 已定义 `.u-paaow-type-field::placeholder` 样式（50% on-surface 透明度）。
- `paaow_render.js` 中所有 `input` / `textarea` **未设置 `placeholder` 属性**，空态仅显示空白底色。
- Memo、Name 等字段的 `formField` 第二参数（label 下方 hint）也为 `null`，双重缺失引导。

## 修复

| 页面 | 字段 | placeholder | 额外 |
|------|------|-------------|------|
| Journal Edit（New Entry） | Memo | `What stood out today?` | 补 form hint：Brief notes on behavior, appetite, or hiding spots. |
| Journal Edit | Relocation day | `1–90` | 清空 value 后可见 |
| Pet Profile（New pet） | Name | `Pet name` | — |
| Pet Profile | Move-in date | `YYYY-MM-DD` | — |
| Pet Profile | Notes | `Favorite blanket scent, vet visit dates…` | 原有 form hint 保留 |

实现：新增 `inputPlaceholder(text)` 辅助函数（复用 `escapeHtml` 转义），统一挂载到 `u-paaow-type-field` 元素。

**改动文件**：`assets/paaow_vault/paaow_panels/paaow_render.js`

## 全库排查结论

- H5 vault 内文本输入框 **仅上述 5 处**（均在 `paaow_render.js`）。
- 其余为 checkbox / range slider，无需 placeholder。
- Flutter 壳 `lib/` 无 `TextField`，无同类问题。

## 验收

- [ ] New Entry → Memo 空态显示灰色 placeholder + label 下 hint
- [ ] New pet → Name / Notes 空态显示 placeholder
- [ ] H5 改动 Hot Restart 即可

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-输入框与选图修复-20260707]]
- [[MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
