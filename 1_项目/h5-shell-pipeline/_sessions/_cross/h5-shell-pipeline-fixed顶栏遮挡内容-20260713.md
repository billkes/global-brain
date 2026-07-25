# h5-shell-pipeline — fixed 顶栏遮挡主内容 · LAYOUT 契约（2026-07-13）

## 背景

Temioo-OC（`h5_oc_shell`）Prepare 页截图：标题区拥挤，Drafts 标签与主按钮被 fixed 顶栏压住。用户反馈**多次复现**，要求治本而非单包 patch。

## 现象

- 顶栏标题「Prepare」与下方主内容重叠
- Drafts / Last run 标签顶部被裁切
- 页面虽写了 safe-area，但顶栏仍像「文字撑高」

## 根因（双因子）

| # | 根因 | 机制 |
|---|------|------|
| 1 | **`--safe-top` 未声明** | Agent 在 `global.css` 使用 `var(--safe-top)`，但未写 `:root { --safe-top: env(...) }` → `calc(56px + var(--safe-top))` 整段失效 → `.page-shell` 的 `padding-top` 为 0 |
| 2 | **顶栏高度与内容 inset 不一致** | `.c-{prefix}-topbar` 用 `min-height: calc(48px + var(--safe-top))`（标题可撑高）；`.page-shell` 硬编码 `56px` → fixed 顶栏实际高度 > 预留 padding |

补充：`dev.h5.build` 前本地 `npm run dev` 时，若未跑 theme/layout sync，问题在开发期即暴露。

## 修复（已实现 · h5-shell-pipeline）

### 1. `scripts/batch/h5_layout_contract.py`

- `LAYOUT:pipeline` 块（末尾追加，覆盖 Agent 错误写法）：
  - `--safe-top/bottom`
  - `--{prefix}-appbar-height: 48px` · `--{prefix}-tabbar-height: 56px`
  - `--{prefix}-page-inset-top/bottom`
  - `.c-{prefix}-topbar`：**固定 `height`**（非 `min-height`），标题 `ellipsis` 防撑高
  - `.page-shell`：`padding: var(--{prefix}-page-inset-top) … var(--{prefix}-page-inset-bottom)`

### 2. 同步挂载点

- `sync_h5_global_theme()` → 自动 `sync_h5_layout_contract()`
- 触发：`skill.tokens` · `dev.h5.build`
- `h5_post_delivery.py --fix` 亦可手动同步

### 3. Gate

- `verify_h5_layout_contract()` 接入 `skill_ux_gate` / `dev.h5.gate`
- 缺 LAYOUT 块、缺 page-inset token、fixed 顶栏但 `.page-shell` 未用 `var(--{prefix}-page-inset-top)` → hard fail

### 4. 模板与 Prompt

- `data/static/templates/h5_vite/src/styles/global.css` 预置 LAYOUT 块
- 新增 `TopBar.vue` · `TabBar.vue` 脚手架组件
- `phase_h5_implementer.txt`：禁止手写顶栏高度 / 硬编码 page-shell padding
- `cursor_rules.py` deflavor：补充 LAYOUT 铁律

### 5. Temioo 即时修复

```bash
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_layout_contract import sync_h5_layout_contract
sync_h5_layout_contract(Path('output/Temioo-OC/Temioo'), write=True)
"
```

## 验收

- `pytest scripts/batch/tests/test_h5_layout_contract.py` 6 passed
- Temioo `verify_h5_layout_contract` → `[]`
- 刷新 Vite dev 后 Prepare 页主内容不再被顶栏遮挡

## 防复发清单

- [ ] Agent 只用 scaffold `TopBar` + `.page-shell`，不重定义 topbar/tabbar 高度
- [ ] 本地 dev 前可跑 `h5_post_delivery <ws> --fix` 同步 LAYOUT
- [ ] `dev.h5.gate` Layout Gate 必须通过再交付

## 导航

- 上级：[[索引-流水线]]
- 案例包：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
- 提纯：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
