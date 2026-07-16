# Letioo — Welcome 灵魂提问 · Export Period Card · Daily 自证时间轴

> 日期：2026-07-16  
> 包：`output/Letioo-Swift/Letioo` · `h5_swift_shell` · Letter Brew H5 栈页 / 引导 / Daily

## 背景

单包 H5 迭代：Welcome 由泛化 consent 改为三步「灵魂提问」引导；Export 对齐 `功能文档.md` Period Card 流程；Daily 顶栏增加自证（语音/手写）时间轴入口；顺带修复 Export 页不可滚动。

## 关键结论

### 1. Welcome — 三步灵魂提问 → 统一 consent 门

| 项 | 说明 |
|----|------|
| 目标 | 3 问（mood / play style / brew pace）个性化 hook，三路径汇合同一 welcome consent 卡；门卡不堆 perk |
| 逻辑 | `WelcomeView.logic.ts`：`pickOption()`、`brewFillLevel`、`liquidHeight`、个性化 hook 文案 |
| 视图 | `WelcomeView.vue`：guide UI + 精简 gate（去掉 3 张 perk 卡） |
| 点击反馈 | 字母散开 → 720ms 内回聚，再进下一步 |
| 酒杯 | 弃用小 `welcome-cup-*`，复用 Mix 风 `glass-cup wine-cup` + glow/pedestal/sparks，约 1.28× scale |
| 布局 | hero 下移；每轮选择 `brewFillLevel` 0→3，液面 28/46/62/78%，随 mood/accent/pace 变色 |

### 2. Export — Period Card 全链路

| 项 | 说明 |
|----|------|
| 问题 | 原页仅文案 + 简陋 canvas，未走 Period Card / 扣费确认 |
| 实现 | `h5/src/lib/exportPeriodCard.ts`：`buildPeriodCardSnapshot()` · `renderPeriodCardCanvas()` · PNG base64 |
| 页面 | `ExportView.vue`：WYSIWYG 卡预览 · 费用 banner · 两步 confirm · `saveImage` bridge · 支持 proof/handwriting |
| 门禁 | `canExport()` / `consumeExport()`：2 次免费，之后 40 coins |
| 样式 | `game-ui.css` → `.export-page` 区块 |

### 3. Export 不可滚动 — 根因与修复

| 项 | 说明 |
|----|------|
| 现象 | Export 栈页内容超出视口无法滚 |
| 根因 | `html/body` 全局 `overflow: hidden`；Export 用 flex + `min-height: 100vh` 无内层滚动容器 |
| 修复 | `page-shell export-page` + `.export-page__scroll { overflow-y: auto; height: 100dvh }` |
| 关联 | 与 [[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]] §栈页内滚一致；非新坑，本包 Export 未套 pattern |

### 4. Daily — 顶栏自证时间轴

| 项 | 说明 |
|----|------|
| 需求 | Daily appbar 右上：日历/时间轴查看 voice & handwriting 自证历史 |
| 数据 | `data.ts`：`proofRecordedAt`、`ProofTimelineEntry`、`loadProofTimeline()`；`DailyRun` 可选 `proofRecordedAt` |
| 排序 | 全量 `daily_runs_v1` 含 `proofKind`；按 `proofRecordedAt` 降序（fallback：`dateKey` noon UTC） |
| 路由 | `/daily/proofs` → `DailyProofTimelineView.vue` |
| 入口 | `DailyView.vue`：settings 前 calendar 按钮 + badge；save 后刷新 count |
| 局限 | 时间轴仅展示（时长 + mic badge），**无** 应用内播放 voice proof |

## 涉及文件（H5）

```
h5/src/views/WelcomeView.vue
h5/src/views/WelcomeView.logic.ts
h5/src/views/ExportView.vue
h5/src/lib/exportPeriodCard.ts
h5/src/views/DailyView.vue
h5/src/views/DailyProofTimelineView.vue
h5/src/store/data.ts
h5/src/router/index.ts
h5/src/styles/game-ui.css
```

## 构建

```bash
cd output/Letioo-Swift/Letioo/h5 && npm run build
```

会话内各轮改动后 build 均通过。

## 未做 / 后续

| 项 | 说明 |
|----|------|
| Export shell  raster frame | `功能文档` 可选 `mediaServe` 壳侧帧，未接 |
| Timeline 空态 seed | `fsgn_seed_bundle_ll/seed_daily_proof_01.wav` 可作 QA demo，未写入 |
| Welcome 微调 | 动画强度、液面比例、文案仍可产品迭代 |

## 未提纯（单包）

- Welcome 灵魂提问三步 + 液面随选填充 — 产品叙事，非跨项目坑
- Period Card 字段映射 — Letioo 业务域

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 同包 Mix：[[Letioo/h5-shell-pipeline-Letioo-Mix玩法与H5打磨-20260716]]
- 栈页布局：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
