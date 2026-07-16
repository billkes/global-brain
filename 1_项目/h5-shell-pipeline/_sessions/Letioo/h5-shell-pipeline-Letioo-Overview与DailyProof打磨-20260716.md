# Letioo Overview 改版 · Daily Proof Timeline · 产品文档同步

## 背景

Letioo（`output/Letioo-Swift/Letioo/h5/`）在 TEST-0714 产包后持续 H5 迭代：Tab4 从发音 Studio 改为 Vault Overview；Daily 增加自证 log 与时间线；审核用 PM 文档需与实现一致。

---

## 1. Tab4：Studio → Overview

### 变更

| 项 | 原 | 现 |
|----|----|-----|
| Tab 文案 | Studio | **Overview** |
| Tab 图标 | 发音相关 | 柱状图 `overview` |
| 路由 | `#/studio`（未改） | 同左 |
| 能力 | IPA + 录音比对 | Vault 总览只读页 |

### Overview 页块顺序（`StudioView.vue`）

1. **Book · All words** — 全词典进度条（不受 Ring 筛选影响）
2. **Brew curve** — 近 14 天累计解锁 SVG 曲线（`BookVaultCurveChart.vue` + `lib/bookVaultCurve.ts`）
3. **Reminder Ring** — All / Mood / Rare+ / EN
4. **Vault Overview 卡栈** — 稀有度、Mood、语言、Fresh unlocks、Most flipped（`BookVaultOverviewPanel.vue`，无跳转 Book 深链）

### Book 页

- 移除 AppBar/Hero 的 Overview 入口与弹层 `BookVaultOverview.vue`
- 专注配方卡横滑 + Ring 筛选

### 关键文件

- `h5/src/views/StudioView.vue`
- `h5/src/components/BookVaultOverviewPanel.vue`
- `h5/src/components/BookVaultCurveChart.vue`
- `h5/src/components/TabBar.vue`
- `h5/src/views/BookView.vue`

---

## 2. Daily 自证 log + Proof Timeline

### Daily 页（`DailyView.vue`）

- 60s 挑战结束后：**Voice proof** / **手写相册** / **拍照**
- Bridge：`startRecording` / `stopRecording` / `writeFile` / `takePhoto` / 相册选图
- AppBar 日历按钮 → `#/daily/proofs`，badge 显示 log 数量

### Proof Timeline（`DailyProofTimelineView.vue`）

- 自定义日期区间（`GcurcDateField.vue` + `lib/dateField.ts`），规避 iOS WKWebView 原生 `type="date"` 紫色横条
- 右上角 **Backfill**：补录过去日期 log，**30 Letter Coins**，仅保存成功后扣币（`BACKFILL_LOG_COIN_COST`）
- `TopBar.vue` 增加 `#right` slot；trailing 区 grid 改为 `auto minmax(0,1fr) auto`，Backfill 按钮样式对齐返回键

### 数据层（`store/data.ts`）

- `saveDailyProof` / `saveDailyProofForDate` / `loadProofTimeline` / `canBackfillProof` / `consumeBackfillProof`
- `ProofTimelineEntry` · `DailyRun.proofKind`（audio | image）

---

## 3. Daily Word Pool 干扰项反馈

### 需求

点击词池中的 **brew**（干扰项）时不弹 snackbar，词块直接变红锁定。

### 实现

- `DAILY_DECOY_WORDS = ['brew']`
- `rejectedWords` + `is-rejected` 样式（红底白字 + 删除线）
- 新一轮 `startChallenge` 重置 rejected 状态

### 文件

- `h5/src/views/DailyView.vue`
- `h5/src/styles/game-ui.css`（`.daily-hunt-chip.is-rejected`）

---

## 4. 产品文档

已同步 **`Letioo/Letioo - Velvet & Spell.md`**：

- 移除 Studio 发音描述，补充 Overview / Proof Timeline / Mix Hint / Backfill IAP
- 审核演示路线 14 步，Tab 改为 Mix · Book · Daily · Overview

**仍待同步**：`功能文档.md` 中 Tab4 仍为 `#/studio` pronunciation（SW-02）。

---

## 5. IAP 消耗点（当前）

| 场景 | 费用 | 常量 |
|------|------|------|
| 周期导出 | 2 次免费，之后 40 coins | `EXPORT_COIN_COST` |
| Mix 拼词提示 | 3 次免费，之后 20 coins | `HINT_COIN_COST` |
| Proof Backfill | 30 coins / 次 | `BACKFILL_LOG_COIN_COST` |

---

## 验证清单

- [ ] `npm run build` 通过，壳内 H5 已更新
- [ ] Overview Tab：进度条 + 曲线 + Ring 筛选统计
- [ ] Daily：录音/拍照 proof → Timeline 可见
- [ ] Backfill：余额不足跳 Store；保存成功才扣 30 coins
- [ ] Word Pool：brew 变红无 snackbar

---

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
