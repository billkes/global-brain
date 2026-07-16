# Letioo — Book 配方卡与 H5 预览对齐

> 日期：2026-07-16  
> 包：`output/Letioo-Swift/Letioo` · `h5_swift_shell` · Book 页 + 全局游戏 HUD 对齐

## 背景

Letioo H5 与 `_preview/letioo-tabs-preview.html` / `preview-canonical.md` 视觉差距大；Book 页三列配方卡翻转后高度撑破、叠字、留白过多且文案偏小。用户要求：**保持 1×3 列，只改 item**；翻转后高度不变；卡片更紧凑、文字更大。

## 关键结论

### 1. 全局 HUD 对齐 preview.tabs

| 区域 | 改动 |
|------|------|
| 主题 token | `global.css` ambient 橙 → indigo/gold；字体 Fredoka/Nunito |
| 游戏 UI | `game-ui.css` 重写：3D 阴影、情绪芯片、酒杯、TabBar SVG |
| 布局 | `App.vue` sparkle；`TabLayout.vue` `page-scroll`；`TabBar.vue` 预览契约 |
| Mix | 杯/液面/情绪芯片结构；右上角金币改 22px 圆形徽章可点跳 `#/store` |
| 设置 | `SettingsView` 去 TabBar；`TopBar` 内置 `router.back()` |

### 2. Book 翻转卡 — 高度锁定 + 叠字修复

| 现象 | 根因 | 修复 |
|------|------|------|
| 翻转后中间卡变长条、行内不齐 | 正面误设 `position: relative`，破坏双面 `absolute` 层叠；`inner` 参与文档流 | `inner` 改 `absolute inset:0` + `contain`；两面 `height:100%` + `translateZ(1px)` |
| 「GLOW WOLF」叠影 | 正反面同显 + 背面重复单词 | 去掉背面重复 `word`；`backface-visibility: hidden` |
| 背面内容夸张 | kicker + 酒杯 + 词 + IPA + pills + Flipped 行过多 | 背面精简：角标 `Notes · N×`、酒杯、IPA、双 pill |

### 3. Book 配方卡 — 紧凑布局 + 放大文案

| 项 | 前 | 后 |
|----|----|-----|
| 行高 `ROW_HEIGHT` | 190px | **148px** |
| 酒杯区 | `flex:1` 吃满纵向留白 | 固定 `flex:0 0 38px`，酒杯 30×38 |
| 稀有度/Notes | flex 占位 | `position:absolute` 角标 |
| 单词 | 12px | **14px**（0.875rem） |
| Mood 标签 | 7px | **9px**（0.5625rem） |
| Reminder Ring 按钮 | min-height 58px，hint 8px | 48px，主 13px / 副 9px |
| 列间距 | 10px | 8px |

## 涉及文件（H5）

```
h5/src/styles/global.css
h5/src/styles/game-ui.css
h5/src/App.vue
h5/src/components/TabLayout.vue
h5/src/components/TabBar.vue
h5/src/components/TopBar.vue
h5/src/components/BookRecipeTile.vue
h5/src/components/BookVirtualDeck.vue   # ROW_HEIGHT=148
h5/src/views/MixView.vue
h5/src/views/SettingsView.vue
h5_site/letioo/index.html              # npm run build 后同步
```

## 构建

```bash
cd output/Letioo-Swift/Letioo/h5 && npm run build
cp dist/index.html ../h5_site/letioo/index.html
```

联调仍走 Vite LAN（编组 B）；见 [[Letioo/h5-shell-pipeline-Letioo-Mix玩法与H5打磨-20260716]] §H5 调试。

## 未提纯（单包）

- CSS 3D 翻转卡 `position:relative` 误覆写导致撑高 — 仅 Letioo Book 踩坑，暂留 `_sessions`
- 窄列卡 `flex:1` 酒杯区造成「大卡小字」 — 布局模式，未达 ≥2 项目门槛

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 对照预览：[[1_项目/h5-shell-pipeline/_sessions/Meowio/h5-shell-pipeline-Meowio-preview.tabs游戏风与p8同步-20260716]]
- Mix 同包：[[Letioo/h5-shell-pipeline-Letioo-Mix玩法与H5打磨-20260716]]
- 编组 B：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL]]
