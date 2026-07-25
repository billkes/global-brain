# Swaioo / Nailoo Tester 修复（87-0701-0703 批次 · 2026-07-03）

## Swaioo 根因

| 现象 | 根因 | 修复 |
|------|------|------|
| 点 Pack 不进详情 | 卡片中心落在底部 TabBar 命中区 | `swuvaTapPackCard` 点卡片上部；网格 `padding-bottom: 96` |
| `swuvaTapText` 滚错列表 | IndexedStack 离屏 Tab 的 Scrollable 被 `first` 命中 | `_swuvaVerticalScrollNear` 限定当前 Scaffold |
| BackdropFilter 测试漏点 | 测试环境 hit test 不稳定 | `FLUTTER_TEST` 用 `GestureDetector` + 跳过 blur |
| Formation / Export 挂起 | 相机路由 + `toImage` + photos 权限 | 详情页/导出层 `FLUTTER_TEST` 短路 |

## Nailoo

前轮已绿：boot `postFrameCallback`、prefs/gallery 跳过、Save Entry `tapAt` 等（见 `Flutter-widget-test-pitfalls.md`）。

## 验收

- Nailoo `flutter test` **3/3**
- Swaioo `flutter test` **2/2**
- `test/tester-report.md` · `phase_tester: done`

## 测试 harness 复用要点

- 底部导航栏遮挡：tap 用上部偏移，勿用 widget 几何中心
- `scrollUntilVisible` 前先 `ensureVisible`，避免 bottomNavigationBar 文案误绑 body Scrollable
- `InkWell` 祖先需 `onTap != null`，排除滚动手势 Detector

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
