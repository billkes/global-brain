# Meowio — 游戏模块收尾 · TabBar · 协议外链 · 默认数据 · 12 次拆分提交

> 日期：2026-07-17  
> 包：`output/Meowio-Swift/Meowio` · batch TEST-0714 · `h5_swift_shell`  
> 仓库：`Meowio-Swift`（领先 origin/master 12 commits，未 push）

## 背景

Meowio 在 preview.tabs 游戏风 pivot 与多轮 H5 打磨后，本批会话完成 **Sanctuary / Studio / Journal / Profile / Store / Welcome** 等核心模块联调收尾，并处理协议外链、默认种子重组、Settings 精简与 git 拆分提交。

## 诉求与完成摘要

| 主题 | 用户意图 | 结果 |
|------|----------|------|
| 协议外链 | 对齐 Letioo：LegalOverlay → Open online document → 系统浏览器 | ✅ `nwmkh_legal_urls.ts` + `openLegalLink` + Swift `handleOpenLegal` |
| TabBar | 第一版 Letioo 式浮动 dock 太花；改为纸感全宽底栏 | ✅ 暖橙线稿图标 + 顶部横条选中态，高度 58px |
| Journal | 成就卡片、Daily Streak 美化 | ✅ 左图右文成就卡；火焰/金币 pill/进度条 |
| Studio | Photo Wall 间距；导出与 Snap Status 预览不一致 | ✅ `studio-wall-preview` 间距；`exportSnapStatusCard.ts` Canvas 合成 |
| Settings | 移除「清理数据」 | ✅ 删 Data 区块与 `clearData` 逻辑 |
| 默认数据 | 首跑不应有 demo 相册/进度 | ✅ `defaultState` / `defaultAssets` / `defaultSeed` 拆分；空 polaroid、0 streak/金币 |
| 产品文档 | 对齐当前 H5 功能 | ✅ `Meowio - Purr & Paws.md` 更新 |
| Git | `/hukess-commit` 拆分多次中文提交 | ✅ 12 commits，工作区 clean |

## 1. 协议 Google Docs 外链（对齐 Letioo）

| 项 | 实现 |
|----|------|
| URL 真源 | `h5/src/legal/nwmkh_legal_urls.ts` |
| 打开 | `openLegalLink()` → Bridge `openLegal`；失败 `window.open` |
| 弹窗 | `LegalOverlay.vue`：说明 + **Open online document**，不展示 URL 明文 |
| 原生 | `rh_web_bridge_handler_vs.swift` → `UIApplication.shared.open` |
| Settings | `SettingsView.vue` 补 Legal overlay 入口 |

**链接**

- 隐私：`1AdwnCWotcutCq68v45iDU20gV4VmmvfvNwYMGgho0OU`
- 用户协议：`1IpyZzbhNSOKr1lD8uQC5oIL1S0KuoA4jKgcMiBYNO7I`

对照：[[Letioo/h5-shell-pipeline-Letioo-协议在线链接-20260716]] · 前序 URL 轮换：[[Meowio/h5-shell-pipeline-Meowio-Log页深色对比度与协议链接-20260717]]

## 2. 核心游戏模块（H5）

### Sanctuary

- `CatRig.vue` SVG 猫咪 Rig + `catRigConfig.ts`
- `StageBoardBackdrop` / `StageBoardSwitcher` / `SimTimeDecor`
- `useCatIdleQuirks`、照料音效 `sanctuarySfx.ts`
- `ambientWallpaper.ts` + `AmbientCanvas.vue` 阶段壁纸

### Studio

- `StudioWallView.vue` 全屏照片墙；`PolaroidWallGrid` / `PolaroidWallOverlays`
- `SnapStatusCard.vue` + `studioSnapStatus.ts`
- **导出修复**：`exportSnapStatusCard.ts` Canvas 渲染完整卡片（非 raw polaroid），与预览 WYSIWYG
- `saveImageToPhotos.ts`、`usePolaroidWallMenu.ts`

### Journal / Profile / Store

- Journal：Daily Streak（火焰/金币/进度条）、成就卡左图右文（高度 ~94px）
- Profile：Cat Diary 时间线（Tab 标签 **Log**）
- Store：品种/配饰购买与 auto-equip

### Welcome

- `ComicTrapFrame.vue` + `comicSfx.ts` 漫画分镜引导
- `usePlazaEntrance.ts` Plaza 入场

### TabBar / Chrome

- 纸感全宽底栏、统一暖橙、线稿 FaIcon（本地 Font Awesome）
- `GameAppBar.vue` / `AppBarExtra.vue`
- `game.css` + `global.css` 大量页面 token（~7k 行增量）

## 3. 数据层重组

| 文件 | 职责 |
|------|------|
| `defaultState.ts` | canonical 默认值真源 |
| `defaultAssets.ts` | seed 背景路径 |
| `defaultSeed.ts` | 首跑 seed + 迁移 `pol_seed_*` / `hd_seed_*` |
| `data.ts` | load fallback 对齐 `defaultState` |
| `achievementCatalog.ts` / `achievements.ts` | 成就系统 |
| `shopCatalog.ts` / `stageBoardCatalog.ts` / `iapCatalog.ts` | 商店与 IAP |

**首跑态**：空 polaroid、0 streak、0 金币、4 任务全未完成、无 demo 日记。

## 4. Settings 精简

- 移除 Data 区块、确认弹窗、`SettingsView.logic.ts` 中 `clearData`
- sections 片段同步：`settings-menu*.frag`

## 5. iOS 侧

- Bridge `openLegal`、种子 polaroid（`brm_seed_bundle_jw/`）
- vault 阶段壁纸同步至 `ios/Meowio/assets/kr_raster_vault_mv/`
- AppIcon / launch placeholder / AccentColor 更新
- `project.yml`、`本包资源布局.json`、`Info.plist`

## 6. Git 拆分提交（12 次）

```
9b18cec docs: 更新 Meowio 产品说明对齐当前 H5 功能
814c5a4 chore: 阶段壁纸/离线图资源、image_prompts 与工程预览
74f3b9d chore(ios): 更新 App 图标、启动图与 Accent 配色
e15e657 feat(ios): Bridge openLegal、种子 Polaroid 与 WebView 调整
ae2d60a feat(h5): 协议 Google Docs 外链与 Settings 精简
6760f45 style(h5): 游戏主题样式与全局布局 token
69a559e feat(h5): 纸感 TabBar、GameAppBar 与 Font Awesome 图标
3dae29d feat(h5): Welcome 漫画引导与 Plaza 入场流程
75e351b feat(h5): Journal 任务/成就、Profile 日记与 Store 商店页
423c2d5 feat(h5): Studio 照片墙与 Snap Status Canvas 导出
25bda47 feat(h5): Sanctuary 照料场景、Cat Rig 与舞台背景
4c50af4 feat(h5): 重组数据层、默认种子与商店/成就/舞台目录
```

## 关键路径速查

```
h5/src/store/defaultState.ts · defaultSeed.ts · data.ts
h5/src/lib/exportSnapStatusCard.ts · openLegalLink.ts
h5/src/components/TabBar.vue · CatRig.vue · SnapStatusCard.vue
h5/src/views/SanctuaryView.vue · StudioView.logic.ts · JournalView.vue
h5/src/legal/nwmkh_legal_urls.ts
ios/.../rh_web_bridge_handler_vs.swift
Meowio - Purr & Paws.md
```

## 遗留 / 注意

- `healthDone` / `logHealthEntry` 仍在 data 层；Journal UI 无 health 任务；成就 `health_notes` 仍依赖 diary 条数
- 品种/配饰在 Store 购买 auto-equip，非 Profile 内切换
- H5 build 多次 ✅；iOS 需重新 build 并同步 `dist/index.html` 后验真机

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 对照包：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- 协议模式：[[Letioo/h5-shell-pipeline-Letioo-协议在线链接-20260716]]
- 前序 Meowio：[[Meowio/h5-shell-pipeline-Meowio-H5打磨Settings对比度与Journal成就-20260717]]
