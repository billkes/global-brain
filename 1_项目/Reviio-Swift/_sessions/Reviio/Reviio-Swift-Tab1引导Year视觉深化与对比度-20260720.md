# Reviio-Swift — Tab1 / 引导页 / Year 视觉深化与对比度修复（20260720）

> 工作区：`Reviio-Swift/Reviio/h5/`（h5_shell 风格，前缀 `wykna`，设计系统 `c-wykna-*`）
> 主题：Reviio「月末习惯复盘」。主色 amber `#D97706`、辅色 emerald `#059669`、米色底；字体 Fira Code / Fira Sans。
> 变更文件：`views/TodayView.vue`、`views/WelcomeView.vue`、`views/HeatmapView.vue`、`styles/global.css`

## 摘要

多轮基于真机截图迭代，围绕「高级感 / 炫酷感 / 创意感 / 对比度」把 Tab1（Today）、引导页 Beat、Year 热力图做视觉深化。核心可复用经验：**共享组件跨明暗背景复用需 scoped `:deep` 覆盖**、**空态热力图别用暖色实填（误读为已点亮）**、**inline style 优先级高于 class（空态背景要交给 class 就别写 inline）**、**SVG 描边渐变在 WKWebView 用 hex 而非 `var()`**、**环内数字居中别用 `align-self:flex-end`（会顶到容器底）**。

---

## 1. 主题绑定的创意锚点：月历热力图 → 复盘

产品核心闭环 = 每日打卡 → 整月点亮 → 月末生成复盘报告。视觉主线统一用「热力图/月历逐日点亮 → 复盘封印」贯穿两页：

- **引导页 Beat0**：把原来「随机点亮抽象方块」换成**玻璃拟态月历卡**，day 格按 `--i` 索引波浪式渐次点亮（`animation-delay: calc(var(--i)*0.09s)`），末尾浮现渐变「Month review ready」封印徽章。空关联 → 强主题关联。
- **Tab1 hero**：嵌「本月」进度可视化 + 「Month-end review · Nd left」入口，把每日动作与月末复盘连起来。

---

## 2. `--wykna-heat-N` 色阶缺失（pipeline 遗漏）

Year 热力图 `background: var(--wykna-heat-{bucket})` 但**全局从未定义** → 格子实际透明。补 emerald ramp，放在 `global.css` 的 **THEME:pipeline 块之外**（那块是 auto-synced 禁止手改）：

```css
:root {
  --wykna-heat-0: color-mix(in srgb, var(--wykna-foreground) 6%, transparent); /* 空=中性低对比 */
  --wykna-heat-1: #D1FAE5; --wykna-heat-2: #6EE7B7; --wykna-heat-3: #34D399;
  --wykna-heat-4: #059669; --wykna-heat-5: #047857;
}
@media (prefers-color-scheme: dark){ :root{ /* 深色另一套 */ } }
```

---

## 3. 空态热力图「空壳感」（核心反馈）

**问题**：0% 时过去日用暖橙实填 → 整块看着像「已点亮」，与「0 lit / 0%」矛盾；大网格空着像空壳。

**修法**：
- 空槽 = `heat-0` 中性透明低对比（读作「空」），只有真正完成的 emerald 才凸显。
- 未来日 = 中性淡虚线（非橙虚线，避免抢眼）。
- Tab1 把 7 列大网格换成**单行「月度脉冲」ribbon**（31 根细条）：空着读作「时间轴」而非「空日历」，占屏小、永远像设计过的；今日格橙环 `today-pulse` 呼吸。

---

## 4. 共享组件跨明暗背景复用 → scoped `:deep` 覆盖（高频 pitfall）

`StreakRing` 底盘默认 `fill: color-mix(ring-color 12%, --wykna-sheet)`（≈不透明浅色盘）。

- **深色引导页**：浅色盘成「贴上去的白饼」。作用域 `:deep` 覆盖为**磨砂玻璃**：`fill: rgba(255,251,235,0.08)`、`stroke` 半透明，glyph 转暖光 `#FDE68A`；外加光晕 halo + 呼吸引导环 + 磨砂底座。
- **浅色列表行**：彩色圆盘 + 硬色轨像贴纸。改为**让卡片带同色场**（`linear-gradient(100deg, color-mix(line-color 13%, card) → card)`）+ **圆盘底与卡片同色系**（`fill: color-mix(ring-color 14%, card)`）→ 图标「长在」卡里，去掉左侧硬色轨。

> 规律：设计系统组件在非默认底色场景复用，别改全局组件，用**页面/行 scoped `:deep()`** 覆盖其内部 track/glyph，并让**容器提供同色场**使其融合。

---

## 5. 环形进度视觉

- 0% 太单调：加**内奖章盘**（径向渐变 + 内阴影 + 高光描边）+ **12 点渐变起点珠**（即使 0% 也有品牌色亮点）。
- 描边渐变用 **SVG `<linearGradient>` + hex stop-color**（`#F59E0B`→`#059669`），**不要用 `var()`**（WKWebView SVG stop 对 CSS var 支持不稳）。

---

## 6. 环内数字居中 pitfall

`0/3`：给分母 `align-self: flex-end` 会把它顶到**整个 label 容器（=环高）底部**，与大数字脱节。

```css
.session-ring__label { align-items: center; }        /* 组整体居中 */
.session-ring__den   { transform: translateY(6px); } /* 仅微调到基线，紧贴 0 右下 */
```

---

## 7. Year 热力图对比度

- **深绿档深字**看不清 → `bucket >= 4` 文字转白（`.heat--strong`）；浅绿档保持深字（浅底白字反而糊）。
- **空月份**极淡看不见 → 冷调中性块 + **可见描边** + muted 文字。
- **inline style 优先级 > class**：空态想让 class 接管背景，**就不能写 inline `background`**：`:style="cell.bucket ? { background: heatVar(cell.bucket) } : {}"`，空态返回 `{}`，再由 `.heat--empty` 类上色。
- 点亮格加顶部高光 `::before` + 同色系彩色阴影；完美月份用 scoped 规则叠加「封印环 + 立体阴影」（否则被 `.heat--strong` 的 box-shadow 覆盖）。

---

## 8. 右上「+」按钮美化

绿→琥珀渐变发闷、与暖标题不搭 → 暖色系 `gold→amber` + 顶部高光 `::after` + **同色系彩色阴影**（替代灰黑 `shadow-md`）+ 按压态。

---

## 验收

- 每轮 `ReadLints` 无报错；`npm run build`（vite singlefile）均通过。
- 未动 baseline reset / pipeline 块，未加裸标签样式，符合 h5 去风味铁律。

---

## 关键路径索引

| 区域 | 路径 |
|------|------|
| Tab1 | `h5/src/views/TodayView.vue` |
| 引导页 | `h5/src/views/WelcomeView.vue` |
| Year 热力图 | `h5/src/views/HeatmapView.vue` |
| 热力色阶 token | `h5/src/styles/global.css`（`--wykna-heat-*`，pipeline 块外） |
| 信号环组件 | `h5/src/components/StreakRing.vue`（`--ring-color` / `c-wykna-ring__*`） |

---

## 导航

- 上级：[[1_项目/Reviio-Swift/_sessions/索引-Reviio]]
- 领域：[[2_领域/UI-设计系统/MOC-UI-设计系统]] — 共享组件跨明暗复用 `:deep`、inline>class 特异度、空态热力图、SVG 描边渐变 hex
