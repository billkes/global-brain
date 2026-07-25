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

## Tab 根页 flex 压缩导致无法滚动（2026-07-15 · Dawnii + Temioo 类案）

**现象**：Insights / Settings 等 Tab 子页内容叠压、无法滚到底；末按钮被 TabBar 遮挡。

**根因**：

1. `.tab-layout > :first-child { display: flex; flex-direction: column }` 使 `.scroll-tab-page` 成为 flex 列容器，子块默认 `flex-shrink: 1` 被压扁而非溢出滚动
2. `h5-app-shell { overflow-y: auto }` 与内层 `scroll-tab-page` 双层滚动竞争（WKWebView 手势失效）

**修复**：

| 项 | 规则 |
|----|------|
| first-child | 仅 `flex:1; min-height:0; width:100%`，**禁**对 scroll-tab-page 强加 flex 列 |
| scroll-tab-page | `display:block; flex:1; min-height:0; height:100%; overflow-y:auto` |
| 外壳 | `.h5-app-shell { overflow: hidden }`，滚动只在内层 |
| 底栏留白 | `padding-bottom: calc(--page-inset-bottom + content-gap + 8px)` |

**会话**：[[1_项目/h5-shell-pipeline/_sessions/Dawnii/h5-shell-pipeline-Dawnii-H5美化与Tab滚动修复-20260715]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/h5-shell-pipeline-Temioo-H5间距与单页美化-20260713]] §Tab 根页

### router-view / keep-alive 导致 Tab 滚动选择器失效（2026-07-16 · Seriyy）

**现象**：已给 `.tab-layout > .settings-page { overflow-y: auto }` 仍无法滚动。

**根因**：`TabLayout` 内 `router-view` + `keep-alive` 渲染，Tab 子页**不是** `.tab-layout` 的直接子节点，子选择器不命中。

**修复**：

| 项 | 规则 |
|----|------|
| 结构 | `tab-layout` → **`tab-layout__main`**（flex:1; min-height:0; height:0）→ router outlet → 页面根 |
| Tab 页 | `.tab-layout__main .settings-page` 等：`height:100%; overflow-y:auto; touch-action:pan-y` |
| Gallery | Hub 内 `.gallery-stage` 单独 `height:0 + flex:1` 内滚 |
| 栈页 | Export / Plaza：根 `overflow:hidden` + `__body` 内滚 |

**会话**：[[1_项目/h5-shell-pipeline/_sessions/Seriyy/h5-shell-pipeline-Seriyy-H5对比度与滚动收尾-20260716]]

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

## 复发案例 · Seriyy Vault Usage（2026-07-16）

美化详情页时把 `.vault-usage-page.page-stack` 写成 `padding: 0 14px …`，覆盖 LAYOUT 契约的 `page-inset-top` → Hero 被 fixed TopBar 盖住。

**教训**：任意页面级 `page-stack` 覆盖只能改左右/底边距；**顶边必须**继续用 `calc(var(--{prefix}-page-inset-top) + …)`。

会话：[[1_项目/h5-shell-pipeline/_sessions/Seriyy/h5-shell-pipeline-Seriyy-VaultUsage美化与顶栏遮挡-20260716]]

## 复发案例 · TabLayout 自定义 header 未用 TopBar（2026-07-16）

| 项 | 说明 |
|----|------|
| **现象** | `dev.h5.gate` 报「H5 stack 页须复用 TopBar 组件」；Letioo/Meowio 多 Tab 页用 `c-{prefix}-topbar__back` 自定义齿轮栏 |
| **根因** | `collect_h5_stack_layout_violations` 检测文件内同时存在 `topbar__back` 子串且无 `<TopBar`；TabLayout `#header` 槽位绕过了共享 TopBar |
| **修复** | Tab 根页改用 `<TopBar title="…" />` + `TabLayout class="page-stack"`；设置入口改用非 `topbar__back` 类名（如 `appbar-action`） |
| **案例** | Meowio `SanctuaryView.vue` 等 5 页（20260716） |

会话：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-TEST0714-LetiooMeowio产包收尾与门禁-20260716]]

## 复发案例 · modal 写在 `.page-shell` 内被 TopBar 盖住（2026-07-17 · Peopio Runs）

| 项 | 说明 |
|----|------|
| **现象** | `c-beydd-dialog-veil`（z-index 120）仍被 fixed `.c-beydd-topbar`（z-index 40）压住顶缘 |
| **根因** | 页面根下 **TopBar 与 `.page-shell` 为兄弟**；shell 无 z-index（auto/0），其整棵子树低于 TopBar；子元素 z-index 只在 shell 内比较 |
| **修复** | ① Sheet 渲染为 **TopBar 同级**（shell 外）；② **`Teleport to="body"`**；③ `.c-beydd-dialog-veil--top` 的 `padding-top` 用 **`--{prefix}-page-inset-top`** 而非仅 `--safe-top` |
| **案例** | Peopio `NewRehearsalSheet` · `DateRangeSheet`（20260717） |

会话：[[1_项目/h5-shell-pipeline/_sessions/Peopio/h5-shell-pipeline-Peopio-Runs与Hub交互打磨-20260717]] §Runs 卡片与弹窗

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 会话：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-fixed顶栏遮挡内容-20260713]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/h5-shell-pipeline-Temioo-H5-UI打磨-20260713]] §栈页底栏 · [[1_项目/h5-shell-pipeline/_sessions/Dawnii/h5-shell-pipeline-Dawnii-H5美化与Tab滚动修复-20260715]] §Tab flex 压缩 · [[1_项目/h5-shell-pipeline/_sessions/Seriyy/h5-shell-pipeline-Seriyy-H5对比度与滚动收尾-20260716]] §tab-layout__main · [[1_项目/h5-shell-pipeline/_sessions/Seriyy/h5-shell-pipeline-Seriyy-VaultUsage美化与顶栏遮挡-20260716]] · [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-TEST0714-LetiooMeowio产包收尾与门禁-20260716]] §TabLayout TopBar · [[1_项目/h5-shell-pipeline/_sessions/Peopio/h5-shell-pipeline-Peopio-Runs与Hub交互打磨-20260717]] §modal 层级
