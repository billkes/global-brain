# Hathoo OC · H5 精修与功能修复

> 日期：2026-07-09  
> 包：`Hathoo-OC` · `h5_oc_shell` · 产出 `output/Hathoo-OC/Hathoo/`  
> 主战场：`h5_site/hahv_entry.htm`

## 诉求

- `/hukess-start` 精修 Hathoo-OC（Tab / Hub / Path Detail / Pose Sketch 视觉与导航）
- Gallery/Camera 选图后 canvas 无图
- Save marks 无反馈
- Practice 列表 item 是否需要详情页 → 落地只读 Session Detail
- Export 底部 snack 对比度不足，需美化

## 改动摘要

### UI 美化

| 区域 | 要点 |
|------|------|
| **底部 Tab** | 毛玻璃、分色激活态（Paths 蓝 / Practice 紫 / Lookup 粉）、顶部指示条 |
| **Hub `/home`** | Hero 条、三张分色入口卡、KPI 三格、双 CTA |
| **Paths / Practice / Lookup** | `tabHeroStrip`、chip、timeline / session 行 |
| **Path Detail** | `pathDetailHero`、`poseRefRowHtml`、milestones 分区卡片 |
| **Pose Sketch** | 说明 Hero、HUD 角标 canvas、Camera/Gallery 工具条、Save 渐变按钮 |

### 布局与导航

- 引入 `--hahv-bar-clear`；`.u-hahv-page` 统一顶距；AppBar 97% 不透明 + blur
- Hub Hero 与固定 AppBar 重叠 → 去掉负 margin
- **Hub 一次性入口**：`TAB_ROOTS`；离开 `/home` 用 `replaceState`；`last_tab_v1` 记录 Tab；有 Tab 历史时 `/home` 重定向到 Tab

### 功能修复

#### Pose Sketch · 选图

- **根因**：`pickImage` 成功只加 `has-image` + snack，未读 `r.path`、未绘制 canvas
- **修复**：`mediaLocalUrl()` → `hahvasset://local/{rel}`；`drawSketchPhoto()`；持久化 `hahv_pose_media_v1`

#### Pose Sketch · Save marks

- **根因**：只写空 `strokesJson: '[]'` + `history.back()`，无 canvas 持久化、Path Detail 无状态
- **修复**：`writeFile` 存 `sketches/sk_*.png`；`persistSketchRecord()`；`U.router.navigate(returnPath)`；pose 行显示「Marks saved · tap to edit」

#### Practice · Session Detail（推荐方案）

- 列表行可点击 → `/practice/:entryId`
- 只读详情：Notes 全文、Milestone、School、Hero（流派/时间/时长）
- **View path** → Path Detail；**Delete session** → 确认后删记录并扣减 school `totalMinutes`
- 列表增加 notes 一行预览（≤48 字）+ `›`

#### Snack 提示美化

- 深绿/深红渐变背景 + `text-shadow` 提升对比度
- 毛玻璃 blur、顶部高光线、内发光边框
- 图标圆形徽章 + 成功态 pulse；弹入 overshoot 动画
- 结构：`c-hahv-snack__icon` + `c-hahv-snack__msg`

## 原生 Bridge（只读，未改）

- `pickImage` → `Documents/poses/pose_{ts}.jpg`；回调 `{ code, path }`
- `writeFile` / `hahvasset://local/` 由 `HahvLaneVault` 提供
- `HahvHostController.m`：`bridgeAsyncActions` 侧 H5 已补 `writeFile` / `readFile`

## 关键代码锚点

```
hahv_entry.htm
├── mediaLocalUrl / drawSketchPhoto / saveSketchMarks
├── renderPracticeDetail / sessionRowHtml（data-nav）
├── sketchReturnPath / latestSketchForPose
└── .c-hahv-snack*（渐变 + 动效）
```

## 待办（未在本轮完成）

- H5 远程部署 / `demo_mock` / batch verify 路径
- 模拟器全链路回归（Hub → Path → Sketch → Save → Practice Detail → Export）

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-H5动效与Tabbar-HUD-20260709]] — Tab 闪屏 / Tabbar HUD 前置
- [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]] — Tab replaceState / Hub 一次性入口

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
