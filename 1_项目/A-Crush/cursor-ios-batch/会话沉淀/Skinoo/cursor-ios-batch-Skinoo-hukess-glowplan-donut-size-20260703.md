# Skinoo hukess 会话 — Glowplan Season goal 圆环尺寸 + 视觉（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 触发链

用户反馈 Glowplan **Season goal 圆环太小** → 放大 → 仍小（根因）→ 视觉升级 → **尺寸过大** 回调 → `/hukess-end`

---

## 交付总览

| 主题 | 状态 | 文件 |
|------|------|------|
| 圆环尺寸（LayoutBuilder + 根因修复） | ✅ | `ikbsy_glowplan_iks_home_kp.dart` |
| 圆环视觉（CustomPaint ocean+slate） | ✅ | `ikbsy_shared_iks_widgets_me.dart` |
| Widget test（RichText KPI） | ✅ | `ikbsy_test_harness.dart` · `main_tool_flow_test.dart` |

---

## 迭代记录

| 轮次 | 用户反馈 | 结论 / 修复 |
|------|----------|-------------|
| 1 | 圆环太小 | `iksSizeMe: 132 → 192` + 等比 stroke — **几乎无视觉变化** |
| 2 | 仍太小 | **根因**：`CircularProgressIndicator` 在 `Stack` 内恒 ~36px，外层 SizedBox 无效 → 后改 CustomPaint 全尺寸绘制 |
| 3 | 尺寸有变化但不美观 | **`_IkbsyDonutRingPainter`**：`StrokeCap.round` · ocean SweepGradient · blur 柔光 · 内盘 `primaryContainer@35%` · RichText **3**/7 + **`check-ins`** · `iksMotionDuration/Curve` |
| 4 | 尺寸太大 | 卡宽 **72% clamp 200–280 → 58% clamp 168–220**；stroke **9% → 8.2%**；`Align` 居中 |

---

## 最终参数

| 项 | 值 |
|----|-----|
| 环径 | **`LayoutBuilder` → `(maxWidth * 0.58).clamp(168, 220)`**（375 屏约 ~190px） |
| 环宽 | **`iksSizeMe * 0.082`** |
| 绘制 | **`CustomPaint`** 非 M3 `CircularProgressIndicator` |
| 中心 | RichText 完成数 w800 + `/target` secondary；可选 **`iksCaptionMe: 'check-ins'`** |
| 布局 | **Season goal** 标签在环**上方** |
| 逻辑 | tap 环 / info → goal breakdown sheet；进度 `${completed}/${target}` 未改 |

---

## 关键文件

| 区域 | 文件 |
|------|------|
| 首页 Season goal | `ikbsy_glowplan_iks_home_kp.dart` |
| 共用 donut | `ikbsy_shared_iks_widgets_me.dart` — `IkbsyProgressIksDonutby` · `_IkbsyDonutRingPainter` |
| 测试 | `test/helpers/ikbsy_test_harness.dart` — **`iksDonutKpiMe('3/7')`**（RichText 拆分后 `find.text` 失效） |

---

## 复用要点

1. **勿** 仅靠增大 `iksSizeMe` 配 M3 `CircularProgressIndicator` + `Stack` — 环仍 ~36px。
2. **Hero KPI** 推荐 **卡宽 55–60%**，clamp **168–220**；**勿** 0.72 / 200–280（贴边过大）。
3. **视觉 lock**：round cap + primary→primaryContainer 渐变 + 柔光；内盘淡 fill；tabular KPI。
4. **Export 静态 donut**（`_iksStaticDonutKp`）尺寸/实现独立，勿与 Home 共用常量。
5. **Widget test**：donut KPI 若 RichText 分 span → **`iksDonutKpiMe(ratio)`** 或 `RichText.text.toPlainText()`。

---

## 第二大脑索引

- `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` — §Skinoo Glowplan（Season goal 圆环）
- `2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls.md` — §Skinoo donut KPI RichText
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-filter-glowplan-ui-20260703.md` — 同页 Quick actions / 空态
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-welcome-glowplan-quickactions-20260703.md` — 同页首轮精修

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
