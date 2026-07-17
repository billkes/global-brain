# Peopio Welcome 三卡引导落地

> 2026-07-17 · 将 Welcome 从功能说明书改为场景引导流

## 做了什么

- `#/welcome` 改为 3 步横向 scroll-snap：Glance → Rehearse → Ready
- 协议勾选 + Continue 仅在第 3 步；前两步为 Next / 滑动
- 主题微演示：档案卡+忌口/礼物 chip、提词滚动+WPM、本地锁
- 修复门闸持久化：`continueFlow` 改为调用 `markWelcomeDone()`（原误写 `beydd_welcome_v1`）
- UUPM 样式加厚：步进氛围 orb、产品 demo chrome、10s 环/conic WPM、信任 chip、CTA 阴影与 44px 圆点热区、步进触发 stagger
- 场景升级：去掉组件缩略图；Glance=电梯门+逐帧揭示+倒计时条；Rehearse=舞台光+聚焦提词+脉冲 WPM；Ready=设备轮廓+勾选清单；文案改为场景播报

## 改动文件

- `h5/src/views/WelcomeView.vue`
- `h5/src/views/WelcomeView.logic.ts`
- `h5/pages/welcome.gate.vue.tpl`
- `h5/src/styles/kit.css`
- `h5/src/styles/ambient.css`
- `视觉蓝图.md` Welcome Gate Canon
- `design-system/peopio/pages/welcome.md`

## 验证

清空欢迎态后冷启动：`localStorage` 去掉 `welcome_done_v1` 与 prefs 中 `welcomeDone`，应见三卡引导；勾选后进 Hub，刷新不再回 Welcome。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
