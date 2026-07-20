# Reviio-Swift — 欢迎页/闪屏页深底暗字对比度修复（20260720）

> 工作区：`Reviio-Swift/Reviio/h5/`（h5_shell 风格，前缀 `wykna`，设计系统 `c-wykna-*`）
> 变更文件：`h5/src/styles/global.css`、`h5/src/views/WelcomeView.vue`

## 摘要

用户反馈欢迎页"对比度不足，疑似默认深色模式"。实为 **配色 token 不匹配** 而非真进深色模式：欢迎页/闪屏页恒定绘制深色沉浸背景，但正文用的 `--wykna-on-ambient` token 被产管线生成成了深色，导致**深字压深底**。

---

## 1. 根因：on-ambient token 与沉浸背景撞色（核心 pitfall）

- 路由 `afterEach` 给 `<html>` 设 `data-wykna-scene`（`router/index.ts`），`welcome/splash` 场景。
- `AmbientCanvas.vue` 对 `[data-wykna-scene='splash'/'welcome']` 恒定绘制深色琥珀→炭黑背景 `#7C2D12 → #431407 → #0F172A`（浅/深模式皆然），注释明确写"so on-ambient (**light**) text reads"。
- 但 `global.css` THEME:pipeline 块里 `--wykna-on-ambient: #0F172A`（深藏青）。
- `global.css` LAYOUT:pipeline 块 `[data-wykna-scene='welcome'] .page-full { color: var(--wykna-on-ambient) }`，标题/正文/eyebrow 全 `color: inherit`。
- 结果：深字（`#0F172A`）压深底 → 对比度失败。**产管线生成 token 时取反了色**（本应 light）。

> 关键判断：用户以为"进了深色模式"，其实 `data-wykna-theme` 无关；沉浸场景背景恒深，问题在文字 token。排查从 `data-wykna-scene` 链路 + `--wykna-on-ambient` 取值切入，而非 theme mode。

## 2. 修复

### 2.1 覆盖 on-ambient（放在 pipeline 块之外，防重产覆盖）

`global.css` THEME/LAYOUT 两块均标注 `auto-synced; do not hand-edit`，故覆盖写在 `/* LAYOUT:end */` **之后**：

```css
[data-wykna-scene='splash'],
[data-wykna-scene='welcome'] {
  --wykna-on-ambient: #FFFBEB;
}
```

属性挂在 `<html>`（scene 属性所在元素），继承到 `.page-full`，标题/正文/eyebrow/Skip 一并转浅。闪屏页 `SplashView` 共用该场景，一并修好。

### 2.2 同意区文字色（kit 类硬编码深色）

`WelcomeView.vue` 最后一屏同意区用 kit 类 `.c-wykna-consent`，其 `color: var(--wykna-foreground)`（深）会盖过 inherit。scoped 样式补 `color: inherit`（scoped 带 `[data-v]` 特异度更高，能赢），并把协议链接（落在渐变最暗处、绿色 `#059669` 对比偏低）提亮：

```css
.welcome-consent { /* ...原 background/border... */ color: inherit; }
.welcome-consent .c-wykna-link { color: #6EE7B7; }
```

---

## 3. 验收

- `ReadLints` 无报错。
- 建议起 h5 dev server 走 splash→welcome 四屏确认标题/正文/同意区/链接均清晰。

---

## 4. 复用规律（可能跨 cursor-ios-batch h5_shell 包）

- **沉浸场景（splash/welcome）背景恒深**，其文字 token（on-ambient / on-* 系）必须是 light；若产管线 THEME 块把它生成成深色 → 全局深底暗字。核查点：`--{prefix}-on-ambient` vs `AmbientCanvas` 对应场景背景明暗是否一致。
- pipeline 自动同步块（`THEME:pipeline` / `LAYOUT:pipeline`）内**不可手改**，修正写在块外覆盖，避免重产被清。
- kit 类（`c-wykna-consent` 等）硬编码 `--*-foreground`，放到沉浸深底上需 scoped `color: inherit` 或场景级覆盖。

## 关键路径索引

| 项 | 路径 |
|----|------|
| 主题 token / 布局 | `h5/src/styles/global.css`（`--wykna-on-ambient`、`[data-wykna-scene]`） |
| 沉浸背景 | `h5/src/components/AmbientCanvas.vue` |
| 场景注入 | `h5/src/router/index.ts`（`afterEach` 设 `data-wykna-scene`） |
| 欢迎页 | `h5/src/views/WelcomeView.vue` |
| 闪屏页 | `h5/src/views/SplashView.vue` |

---

## 导航

- 上级：[[1_项目/Reviio-Swift/_sessions/索引-Reviio]]
- 领域：[[2_领域/UI-设计系统/MOC-UI-设计系统]] — 深底暗字（沉浸场景 on-ambient token 撞色）· 参见 UI反模式速查表 §Color Contrast 4.5:1
