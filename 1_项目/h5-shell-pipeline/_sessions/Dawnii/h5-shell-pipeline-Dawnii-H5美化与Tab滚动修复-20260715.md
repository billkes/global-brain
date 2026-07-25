# h5-shell-pipeline — Dawnii H5 美化与 Tab 滚动修复（20260715）

> 工作区：`h5-shell-pipeline/output/Dawnii-Swift/Dawnii/h5/`  
> 包名：Dawnii · 前缀 `pwdjq` · `h5_swift_shell` · batch TEST-0714  
> 产物：`h5_site/pwdjq_entry.htm` · `pwdjq_baseline.css`

## 摘要

Hub 立方体堆 UI 打磨（字号、折叠视图、grade 差异化样式）、Replay All 月历二次过滤、Settings/Splash/Legal 等编组 E 收尾；Insights/Settings **无法滚动、区块叠压** 与 Export 按钮贴 TabBar 三类布局问题已修复。

---

## 1. Hub 立方体堆

| 项 | 文件 | 变更 |
|----|------|------|
| 顶面/侧面字号 | `hub-cube.css` · `DayCubeStack.vue` | 今日块顶面 20px、LOOP 26px、GRADE 22px；历史块相应缩小；修复 `.c-pwdjq-iso-box--dim` 压回 8–11px |
| 折叠 Earlier days | `hub-cube.css` · `HubView.vue` | 展开时 cube `opacity: 0.34`；archive 面板高度对齐 pile；`--pwdjq-hub-showcase-h: 300px` 防跳动 |
| Timeline 分层 | `hub-cube.css` | 卡片 `z-index: 4` > cube stage；`margin-top: -18px` 贴叠 |
| **Grade 差异化** | `dayCube.ts` · `DayCubeStack.vue` · `hub-cube.css` | `cubeGradeTone()` → `c-pwdjq-iso-box--tone-{legend|a|b-plus|b|c}`；三面 fill / drop-shadow / 文字色；S·Perfect 金面脉冲；字体 `--pwdjq-font-display` + `tabular-nums` |

---

## 2. Replay「All」性能

| 项 | 文件 | 变更 |
|----|------|------|
| 月历二次过滤 | `lib/replayCalendar.ts` · `ReplayView.vue` · `app-pages.css` | All 模式默认只渲染当月；点选单日再过滤，避免一次渲染全量 |

---

## 3. 其他 H5 美化（同会话前期）

| 区域 | 要点 |
|------|------|
| Settings 钱包 | Vue class `c-pwdjq-settings-wallet*` 与 `app-pages.css` 对齐 |
| Splash | `SplashView.vue` hero 收拢、光晕/环、入场动画 |
| Legal 弹窗 | 自上而下 + 滑入；宽度审计告警仍 Open（蓝图 `min(90vw,340px)` vs 当前 `100%`） |
| Welcome 编组 E | checkbox/18+ 字号 0.875rem；Recall 输入 `spellcheck` 等 |

---

## 4. Tab 页滚动与底栏间距（本次重点）

### 现象

- **Insights**：Export Weekly Report 被 TabBar 遮挡，页面无法滚到底
- **Settings**：Legal / Data / Exports 等区块垂直叠压、文字挤在一起
- 用户反馈「页面无法滚动，有部分视图有异常」

### 根因

1. **Flex 压缩陷阱**：`.tab-layout > :first-child { display: flex; flex-direction: column }` 使 `scroll-tab-page` 成为 flex 容器，子块（settings-block 等）默认 `flex-shrink: 1`，在固定视口内被**压缩**而非溢出滚动
2. **双层滚动竞争**：`h5-app-shell { overflow-y: auto }` 与内层 `scroll-tab-page` 同时可滚，WKWebView 手势常落在外层或无效
3. **底栏留白不足**（首轮修复）：`padding-bottom` 仅等于 TabBar 高度，末按钮贴导航栏上沿

### 修复

| 文件 | 变更 |
|------|------|
| `app-pages.css` | 去掉 first-child 的 flex 列；`.tab-layout .scroll-tab-page` 设 `flex:1` + `min-height:0` + `height:100%` + `display:block` + `overflow-y:auto` |
| `app-pages.css` | `.scroll-tab-page` 底 padding 加 `content-gap + 8px` |
| `global.css` | `.h5-app-shell` 改 `overflow: hidden`，滚动只在内层 scroll 容器 |

### 验收

```bash
cd output/Dawnii-Swift/Dawnii/h5 && npm run build:deploy
```

iOS 壳杀 App 重开或清 WKWebView 缓存后：Insights 可滚至 Export 按钮；Settings 各 section 正常间距、可滚动。

---

## 5. 待办（未在本篇关闭）

- 编组 E：`backdrop-filter` 13 处审计
- Legal 弹窗宽度 vs 蓝图
- z-index token 化

---

## 关键路径索引

| 功能 | 路径 |
|------|------|
| 立方体 | `h5/src/components/DayCubeStack.vue` · `styles/hub-cube.css` · `lib/dayCube.ts` |
| Tab 滚动 | `styles/app-pages.css`（`.tab-layout` / `.scroll-tab-page`）· `styles/global.css`（`.h5-app-shell`） |
| Tab 壳 | `layouts/TabLayout.vue` · `components/TabBar.vue` |
| Insights / Settings | `views/InsightsView.vue` · `views/SettingsView.vue` |

---

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Dawnii]]
- 布局 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]] §Tab 根页 flex 压缩
- 对照：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/h5-shell-pipeline-Temioo-H5间距与单页美化-20260713]]（Tab 根页滚动条风味）
