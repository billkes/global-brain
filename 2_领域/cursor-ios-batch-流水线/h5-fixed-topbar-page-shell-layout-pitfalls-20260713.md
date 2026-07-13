# H5 fixed 顶栏遮挡主内容 · LAYOUT 契约 pitfalls（2026-07-13）

## 适用

`h5-shell-pipeline` 全部 `h5_*_shell` 包；Vite + Vue 源（`h5/src/`）。

## 现象

- fixed 顶栏与主内容重叠，标题区拥挤
- Drafts/按钮顶部被裁切
- 已配 safe-area 仍遮挡（dev 期尤其明显）

## 根因

1. **`--safe-top` 缺失** → 所有 `calc(* + var(--safe-top))` 失效 → `.page-shell` 无上内边距
2. **顶栏 `min-height` + 内容区硬编码 `56px`** → 实际顶栏高度 > 预留 padding，标题可撑高

## 必须做法

| 项 | 规则 |
|----|------|
| 安全区 | `:root` 声明 `--safe-top/bottom: env(safe-area-inset-*, 0px)`（LAYOUT 块内） |
| 顶栏 | `position: fixed` + **固定 `height: var(--{prefix}-page-inset-top)`**，禁 `min-height` 撑高 |
| 标题 | `line-height` + `ellipsis`，禁换行撑高 |
| 内容区 | `.page-shell` 使用 `padding-top: var(--{prefix}-page-inset-top)`，禁硬编码 `56px` |
| 底栏 | Tab 页：对称 `--{prefix}-page-inset-bottom`；**无 Tab 栈页**（Wizard / Run Detail 等）用 `page-stack` + `calc(12px + var(--safe-bottom))`，禁把 Tab 高度叠进固定 footer |

## 栈页固定底栏（2026-07-13 · Temioo Wizard 首案）

无 TabBar 页面若 `page-shell` + `--page-inset-bottom` 与组件内 `padding-bottom` 叠加，底栏按钮下方会出现 **~56px 多余空白**（误预留 Tab 高度）。

| 页面类型 | 内容区 class | 底栏 padding |
|----------|--------------|--------------|
| Tab 根页 | `page-shell` | — |
| 栈页（Wizard 等） | `page-stack` | `calc(12px + var(--safe-bottom))` |
| 内容区 clearance | — | `calc(72px + var(--safe-bottom))` |


## 流水线机制（勿手改）

- `LAYOUT:pipeline` 块由 `sync_h5_layout_contract()` 追加在 `global.css` **末尾**
- 同步：`skill.tokens` · `dev.h5.build` · `h5_post_delivery --fix`
- Gate：`verify_h5_layout_contract()`（`dev.h5.gate` hard）

## 本地 dev 速修

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -m batch.h5_post_delivery output/<App>/<App> --fix
# 刷新 npm run dev
```

## 相关规范

- 《H5去风味规范.md》§4 AppBar fixed + 内容区 padding-top
- `data/static/templates/h5_vite` · `TopBar.vue` / `TabBar.vue`

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 会话：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-fixed顶栏遮挡内容-20260713]] · [[1_项目/h5-shell-pipeline/_sessions/Temioo/h5-shell-pipeline-Temioo-H5-UI打磨-20260713]] §栈页底栏
