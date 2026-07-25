# Hathoo OC · H5 动效与 Tabbar HUD

> 日期：2026-07-09  
> 包：`Hathoo-OC` · `h5_oc_shell` · 产出 `output/Hathoo-OC/Hathoo/`

## 诉求

- OC/H5 Loading 与动效美化、对比度提升
- Tab 切换闪屏根治
- 紧扣 Retro-Futurism / HUD 主题的差异化视觉
- **底部导航栏**加与内容区一致的 HUD 甲板感

## 改动摘要

### OC · `HahvHostController.m`

- Launch Veil：深蓝 HUD 卡片 + spinner + 10s 超时 Retry；淡出 0.32s
- Retry 面板弹簧入场

### H5 · `h5_site/hahv_entry.htm`

| 模块 | 要点 |
|------|------|
| **Loading** | `showBarrier` 深色卡片 + spinner + 淡入淡出；snack / confirmDialog 入场出场 |
| **Tab 闪屏** | 删整页 `is-route-out` opacity；Tabbar 固定挂 `body`（`#hahv-tabbar`）；内容区横向滑入 `u-hahv-tab-stage--fwd/back`；Paths 筛选就地更新 `#hahv-paths-panel` |
| **创意 HUD** | Splash 轨道环/扫描线；Tab Hero 光扫；Path 卡片 Lv 脉冲/进度光泽/时间线错落；Milestone 呼吸光晕；Section 渐变竖条 |
| **Tabbar HUD** | 扫描纹理 `__scan`；四角描边 `__corner`；指示器霓虹描边+顶光条+内发光（随 tab 变色）；切换指示器 pulse + 图标 pop；点击 ripple；未选中图标略淡 |

### 关键实现

- `ensureTabBar()` / `syncTabBar()`：`data-active-tab` 追踪；切换时 `is-pulse` / `is-pop`；`hahvReducedMotion()` 跳过动画
- Tabbar 点击：`is-ripple` + `--hahv-ripple-x/y` 定位
- **禁止**恢复整页路由 opacity 淡出（会闪屏）

## 本地预览

```bash
cd Hathoo/h5_site && python3 -m http.server 8080
# 打开 hahv_entry.htm，切换 Paths / Practice / Lookup
```

## 关联（同批次未验收）

- IAP 测试包名：`test.duckegg.ios` · Plaza `311400` → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-测试包名与Plaza内购-20260709]]
- 本地蓝屏 / 双击去风味 → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC本地调试蓝屏与双击去风味-20260709]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]] §10
