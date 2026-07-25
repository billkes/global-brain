# h5-shell-pipeline — Temioo H5 间距与单页美化（20260713）

> 工作区：`h5-shell-pipeline/output/Temioo-OC/Temioo/h5/`  
> 包名：Temioo · 前缀 `uhfnf` · `h5_oc_shell`  
> 触发：模拟器走查 — 标题贴内容、Rhythm Export / Live 页观感、Prepare 右侧滚动条

## 摘要

在 [[h5-shell-pipeline-Temioo-H5-UI打磨-20260713]] 之后，继续 **全局间距契约 + 三页单包美化 + Tab 根页去滚动条风味**；模板与 `scripts/batch/` 同步，Temioo 产包已应用。

---

## 1. 全局标题/内容间距

**现象**：Coin Store「Standard packs」、Hub「Your Drafts」、Settings 分组标题等与下方内容仅 8px，贴边感强；TopBar 与首屏内容无呼吸。

**修复**（流水线模板 → `sync_h5_page_scaffold` / `sync_h5_layout_contract`）：

| 项 | 变更 |
|----|------|
| `--{prefix}-page-content-gap` | 新增 `12px`，`.page-shell` / `.page-stack` 顶 padding 叠加 |
| `.c-{prefix}-section-head` | `margin-bottom` 8→14px，`margin-top: 4px` |
| `.c-{prefix}-settings-group-label` | `margin-bottom` 8→12px |

**关键路径**：

- `data/static/templates/h5_vite/sections/css/draft-list.css.frag`
- `data/static/templates/h5_vite/sections/css/settings-menu.css.frag`
- `scripts/batch/h5_layout_contract.py`
- `data/static/templates/h5_vite/src/styles/global.css`

---

## 2. Rhythm Export 页美化

**现象**：配额文案、预览卡、Publish 按钮纵向拥挤；长标题溢出。

**修复**（Agent 页 `ExportView.vue` + `ExportView.logic.ts`）：

- 配额改为 stat pill；hero 左色条 + 三列 KPI
- Section rhythm 卡片：Insights 同款 track + 渐变柱（绿/橙超时）
- 固定 footer + 金币确认/发布 loading 与 Store IAP barrier 对齐
- 导出 `freeRemaining`、`paceLabel` 供模板使用

---

## 3. Live 排练页美化

**现象**：WPM/计时/脚本行贴顶栏；End / Next 底栏无层次。

**修复**（`LiveView.vue` + `LiveView.logic.ts`）：

- 固定 HUD：Section x/y pill、Now reading 标题、双指标卡、段计时 + WPM 双进度条
- 提词区 `padding-top` 与 HUD 解耦；已读行 `opacity: 0.42`
- 最后一节按钮文案 `Finish run`；footer 毛玻璃

---

## 4. Prepare（Hub）滚动条风味

**现象**：Tab 根页右侧出现系统/网页纵向滚动条轨道（dev 模拟器明显）。

**根因**：`body` 承担纵向滚动；`::-webkit-scrollbar { display: none }` 无法完全隐藏 WKWebView/浏览器 document 滚动指示。

**修复**（模板 + Temioo `global.css`）：

```css
html, body { height: 100%; overflow: hidden; overscroll-behavior: none; }
#app { height: 100%; overflow: hidden; }
.h5-app-shell {
  height: 100%;
  overflow-y: auto;
  overflow-x: hidden;
  scrollbar-width: none;
  -webkit-overflow-scrolling: touch;
}
.page-shell { overflow-x: hidden; max-width: 100%; min-height: 100%; }
```

- `chip-rail`：`overflow-y: hidden` + webkit scrollbar 宽高 0
- 与 [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §10「body 禁滚、内层滚动」一致，Vite 源落地为 `.h5-app-shell`

**测试**：`test_h5_deflavor_audit.py`、`test_h5_layout_contract.py` 通过。

---

## 5. 未在本轮 commit

用户未要求 git commit；改动分布于：

- 流水线：`h5_layout_contract.py`、模板 `global.css`、`chip-rail.css.frag`、`draft-list.css.frag`、`settings-menu.css.frag`
- Temioo 产包：`global.css`、`ExportView.*`、`LiveView.*`、`InsightsView.vue`（WPM head 间距）

---

## 验证清单

```bash
cd output/Temioo-OC/Temioo/h5 && npm run dev
```

- Prepare：无右侧滚动条轨道；Section 标题下留白
- Coin Store / Settings / Hub：区块标题间距
- Rhythm Export：KPI +  rhythm 柱 + footer
- Live：HUD 不挡首行；提词滚动正常

---

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
- 前序：[[h5-shell-pipeline-Temioo-H5-UI打磨-20260713]]
- 布局契约：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
- 滚动条去风味：[[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]]
