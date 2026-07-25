# h5-shell-pipeline — Temioo H5 UI 打磨（20260713）

> 工作区：`h5-shell-pipeline/output/Temioo-OC/Temioo/h5/`  
> 包名：Temioo · 前缀 `uhfnf` · `h5_oc_shell`  
> 触发：加工 checklist 完成后模拟器走查 + 用户截图反馈

## 摘要

本轮在 Temioo-OC 产包上完成 **H5 视觉/交互打磨**（未要求 commit 推送的部分见文末「待提交」）。同步回灌流水线模板与 `scripts/batch/` 默认 token，避免后续包复现同类问题。

## 1. 深色模式对比度

**现象**：Prepare / Hub 深色模式下副文案、KPI 标签、Pipeline 非激活步、Tab 非选中项对比不足。

**修复**（`h5/src/styles/global.css` THEME 块 + `scripts/batch/h5_theme_tokens.py`）：

| Token | 原值 | 新值 |
|-------|------|------|
| `--on-muted` | `#94A3B8` | `#CBD5E1` |
| `--border` | `rgba(255,255,255,0.08)` | `0.14` |
| `--muted` | `#201C27` | `#2A2636` |
| `--ambient-grid` | 几乎不可见 | `rgba(255,255,255,0.08)` |

表单 label / placeholder 在深色下 `opacity` 0.72→0.88–0.9，避免二次压暗。

## 2. Bridge Plaza 美化 + IAP 反馈

**现象**：Bridge Plaza 为裸按钮矩阵；`purchase` 成功后仅底部 JSON，用户无法确认是否扣款成功。

**修复**：

- 新增 `PlazaView.logic.ts`：分组卡片（Shell / Files / Media / IAP / Legal）、三态（Ready / Running / OK / Failed / Cancelled）
- 支付成功：**绿色结果横幅** + Snack `Purchase confirmed` + 展示 `productId` / `transactionId`
- 取消：橙色「Cancelled · No charge was made」
- Coin Store Snack 改为 `Purchase complete · +N coins`
- 流水线：`plaza.vue.tpl`、`plaza.logic.ts.tpl`、`h5_plaza_purchase.py` 扫描 logic 文件、`sync_h5_plaza_scaffold` 双文件落盘

## 3. 底部 Tab 切换卡顿

**现象**：Prepare / Runs / Insights / Settings 切换有 fade + 上滑 + `out-in` 双段动画，观感卡顿。

**修复**（`App.vue` + `TabBar.vue` + `motion.css`）：

- Tab 根路由：`keep-alive` + **无路由 transition**
- 移除滑动 orange 指示条 → 当前项顶部 **静态 3px 色条**
- 子页（Wizard / Run Detail）仍保留 push/pop

## 4. Prepare 页装饰动效去卡顿

**现象**：KPI 数字滚动、波形弹跳、列表 stagger、进度条缓动叠加显得「土」且卡。

**修复**：

| 区域 | 之前 | 现在 |
|------|------|------|
| KPI | `useCountUp` 滚动 | 直接显示 |
| Live Pace 条 | width transition | 即时 |
| Structural Overtime 波形 | 7 柱 infinite scaleY | 固定高度渐变柱 |
| Draft / Run 列表 | `u-uhfnf-stagger-item` | 直接渲染 |
| 背景扫描线 | 全局动画 | 仅 `data-uhfnf-scene=live` |
| Pipeline 1–4 | 隐式过渡 | `transition: none` |

模板同步：`feature-bento.css.frag`、`page-scaffold.css.tpl`、`wizard-lane.css.frag`。

## 5. Wizard 底栏下方留白过大

**现象**：Rehearsal plan 页「Previous step / Next」下方大块空白。

**根因**：无 TabBar 的栈页误用 `--uhfnf-page-inset-bottom`（含 56px Tab 高度），且 `page-shell` 与 `wizard__body` 底部 padding **叠加**。

**修复**：

- `page-shell` → `page-stack`（仅 `safe-bottom`）
- 内容区 `padding-bottom: calc(72px + var(--safe-bottom))`
- 固定 footer：`calc(12px + var(--safe-bottom))`，禁 `page-inset-bottom`
- 同步 `RunDetailView.vue` 同模式

**约定（栈页固定底栏）**：

```
有 TabBar  → page-shell + --page-inset-bottom
无 TabBar  → page-stack + --safe-bottom + 栈 footer 高度（≈72px）
```

## 6. 流水线 / checklist 侧（本轮前序，索引见 [[H5壳加工索引-20260713]]）

- H5 壳加工 checklist 扩至 **18 步**（#18 H5 去风味）
- #09 Legal：H5 仅 **bundled** 静态文档
- #13 版本号纠正为 **1.0.0**
- `h5_theme_tokens.py`、`native_launch_style.py` 深色 token 默认值已对齐

## 待提交（Temioo-OC.git）

用户未在本轮明确要求 commit；以下改动在 `output/Temioo-OC/` 工作区，**可能未推送**：

- 深色对比度、Plaza 改版、Tab/动效、Wizard 底栏、TopBar 返回按钮美化
- 建议单主题 commit 后 `git push origin master`

## 验证

```bash
cd output/Temioo-OC/Temioo/h5
npm run dev          # 模拟器 h5EntryUrlDev
npm run build:deploy # 生产 h5_site
```

- 深浅色 Prepare / Settings
- Bridge Plaza → Test purchase → 横幅 + Snack + transactionId
- Tab 四页切换无过渡
- Wizard Step 2 底栏贴底

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
- 加工台账：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/H5壳加工索引-20260713]]
- 布局相关：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
- 续篇：[[h5-shell-pipeline-Temioo-H5间距与单页美化-20260713]]
