# Mockoo 匹配结果空白 + Step11–14 导航栈精简

> 2026-07-10 · h5_swift_shell · Match Wizard / Results / Shortlist · 活跃批次 task.csv

## 背景

QA 按 `Mockoo - Steady & Revise.md` Step 10–14 走匹配闭环：

| Step | 预期 |
|------|------|
| 10 | Style chip → See matches → Top 6 + match reasons |
| 11 | 点礼物卡 → Gift detail + why matched |
| 12 | Add to shortlist / Build shortlist → 最多 3 件 |
| 13 | Save shortlist → Ribbon Tab |
| 14 | Match → History → 刚才会话出现 |

用户反馈：**Step 10 结果页空白**；Step 11–14 功能可走通但 **返回栈过深**。

## 问题一：Your matches 空白

### 现象

Wizard Step 4 选 style → **See matches** 后进入 `Your matches`，仅见标题，无 Top 6 卡片与 match reasons。

### 根因

| # | 点 | 说明 |
|---|-----|------|
| 1 | GSAP `from({ opacity: 0 })` | `animateGiftCards` 对 `.gift-card` 设初始透明；动画被重复触发或与路由 `page-fade` 叠加中断后，卡片 **inline opacity 仍为 0**（DOM 在、不可见） |
| 2 | 结果页未渲染 `matchWhy` | `GiftCard` 无 reasons 字段，与用例「Top 6 + match reasons」不符 |
| 3 | 次要 | `runMatch` 本身正常（minimal + fragrance + birthday + band20_40 仍有 6 条）；非引擎空结果 |

### 修复

**路径**：`Mockoo-Swift/Mockoo/h5/src/`

| 文件 | 改动 |
|------|------|
| `utils/motion.ts` | `killTweensOf` + `gsap.fromTo` 明确结束 `opacity: 1` |
| `components/GiftCard.vue` | 新增 `reasons?: string[]` 列表展示 |
| `views/match/ResultsView.vue` | 读 `history.state.session` 兜底 IDB；传 `matchWhy`；空态文案 |
| `views/match/WizardStyleView.vue` | `router.replace` + `state: { session }` |

## 问题二：Step 11–14 页面栈过深

### 现象

Wizard → Results → Gift → Shortlist → Ribbon → Match → History 全程 `push`，返回需连按多次；Tab 切换也叠历史条目。

### 优化策略

| 场景 | 原 | 改 |
|------|----|----|
| Wizard 2–4 步 | `push` | `replace`（完成后栈：`Match → Results`） |
| Gift → Shortlist | `push` | `replace` |
| Results → Build shortlist | `push` | `replace` |
| Save shortlist → Ribbon | `push` | `replace('/app/ribbon')` |
| Tab 切换 | `router-link` 默认 push | `switchTab` → `router.replace` |
| Gift detail fallback | `/app/match` | 有 sessionId 时回 `/app/match/results/:id` |

新增 `utils/nav.ts`：`switchTab`、`routeWithSession`（带 session 的 history.state，供 Results / History 即时渲染）。

### Step 11–14 链路确认

- **11**：Results `push` gift（保留返回 Results）；GiftDetail 读 session 展示 `matchWhy` ✅
- **12**：Add to shortlist `replace` shortlist；或回 Results 再 Build shortlist ✅
- **13**：Save `replace` Ribbon Tab ✅
- **14**：Tab Match（replace）→ History（push）→ `listSessions()` 含新 session ✅

## 同会话其它已完成（摘要）

| 主题 | 要点 |
|------|------|
| Logo / 启动图 / Splash | PNG 链路一致；Veil 用 `LaunchPlaceholder` |
| IAP 测试 | Bundle `test.duckegg.ios`；SKU `311400` |
| Feedback | loading ~1.2s 后 `router.back()` |
| Setup | 移除 Try demo friends |
| 默认 seed | Elise/Sofia/Camille + 礼物/头像图 |
| Prefs Save | save 后 `router.back()` |

## 构建

```bash
cd Mockoo/h5 && npm run build
cp dist/index.html ../ios/Mockoo/Mockoo.html
```

`npm run build:ios` 若 `install:assets` 缺 gift-src 可暂用上述两步。

## 复用要点

| 勿 | 宜 |
|----|-----|
| 列表入场 `gsap.from({ opacity: 0 })` 无兜底 | `fromTo` 结束 opacity:1；重复动画前 `killTweensOf` |
| 多步 Wizard / 流程结束仍 `push` | 中间步与完成页用 `replace`；Tab 根用 `replace` |
| 结果页只存 IDB、首屏等异步 | 关键对象经 `history.state` 带到下一屏 |

## 导航

- [[索引-Mockoo]]
- [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]] §11
- [[MOC-cursor-ios-batch]]
