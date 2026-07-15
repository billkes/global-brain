# Dawnii — H5 打磨 · 立方体文案 · Replay 选周加载（2026-07-15）

> 包：`output/Dawnii-Swift/Dawnii/` · `h5_swift_shell` · Re:Day / Dawnii（teal + orange）  
> 会话：[Dawnii H5 打磨](d77f5495-3f54-479c-bcc9-71d8680fdcec)

## 背景

产包后真机/模拟器联调（壳加载远程 Vite `5174`），对弹层、欢迎页、导出卡、Seed、Hub 立方体与 Replay 做一轮交互与视觉打磨。

## 完成项

| 主题 | 要点 |
|------|------|
| MediaSourceSheet | 图标尺寸、主次按钮、sheet 过渡 |
| 弹层过渡 | 统一 `pwdjq-sheet` / `pwdjq-dialog` Transition（Recall / Legal / Store / Settings） |
| Welcome | `WelcomeIllustration.vue` 等距立方体插画，跟深浅主题 |
| TopBar 遮挡 | 去掉 Detail/Export/Store 等 `padding-top: 0`，保留 `--pwdjq-page-inset-top` |
| Export 周报卡 | 重写 `exportWeeklyCard.ts`（KPI 环 / brand / bosses） |
| Launch 占位 | 立方体去文案加纹理；进度条约 38% |
| Seed 编组 I | 实拍 lifestyle JPG 入 `dzvv_seed_bundle_sy`；gate 0 violation |
| Hub | 时间线动态 caption；立方体微动效（orbit / glow / sparks） |
| Recall 流星 | 选图/跳过均关聊天 → `playMeteorToCubes` → 再 `addActivityToDay` |
| 立方体文案 | SVG 三面等距 transform；顶面加深对比 `#1c0a04` |
| Replay | **未选周不加载列表**；日历点周或 This Week 后才出 cards |

## 踩坑（包内）

1. **`loadDays()` 非响应式**：`cubeModel` / `hubKpis` 的 computed 只调 `loadDays()` 时，保存后分数不刷新。修复：`void today.value` 建立依赖后再 `buildCubeStack(loadDays(), …)`。
2. **Skip 无动画**：`withMeteor` 曾绑定 `photoPath`；Skip 也应 `withMeteor: true`，与选图同路径。
3. **流星不可见**：WKWebView 下 WAAPI `left/top` 不可靠 → 改用 rAF + `transform`；sheet leave 后再播（~280ms）。
4. **等距面文字**：平面 `<text>` 像浮层；顶面 `matrix(0.88,0.51,-0.88,0.51)`，左右 `skewY(±30)` 对齐 `atan(29/50)`。
5. **顶面对比度**：白描边冲淡深色字；改为近黑棕填充 + 暗描边。
6. **Replay 默认出数据**：`filter==='week'` 自动绑本周、`all` 出整月；改为 `selectedWeekStart` 门控，无选周 `filtered=[]`。

## 关键路径

- `h5/src/components/{MediaSourceSheet,RecallSheet,DayCubeStack,WelcomeIllustration}.vue`
- `h5/src/views/{HubView,ReplayView,ExportView,SplashView,WelcomeView}.vue`
- `h5/src/lib/{meteorFly,exportWeeklyCard,replayCalendar}.ts`
- `h5/src/styles/{app-pages,hub-cube,interactions}.css`

## 结论

Dawnii Hub/Replay 交互闭环可用：补记带落点动画与分数刷新；立方体文案贴面；Replay 先选周再加载。壳仍可指远程 Vite，发版前 `build:deploy`。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Dawnii]]
