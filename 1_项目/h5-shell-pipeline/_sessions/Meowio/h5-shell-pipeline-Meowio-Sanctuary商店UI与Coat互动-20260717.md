# h5-shell-pipeline · Meowio Sanctuary 面板 / Store 卡片 UI · Coat 互动衰减

> 2026-07-17 · batch TEST-0714 · 活跃包 Meowio-Swift · `h5_swift_shell`

## 背景

Meowio Sanctuary 在 CatRig / 四动作 / 模拟时间 / 背景板切换等能力落地后，用户连续反馈 **猫猫面板顶部左中右控件占位过大且高度不齐**、**四动作卡片与 Store 列表 item 需统一「大图标水印 + 径向半透明背景」视觉**、**Store Stage backgrounds 左下角出现空框**、以及 **互动时应小幅降低清洁值且越脏掉越多**。

## 诉求摘要

| 主题 | 用户意图 |
|------|----------|
| 面板顶栏 | 左上模拟时间、中间 stage hint、右上背景切换 — 紧凑且 **高度一致** |
| 四动作卡 | 图标放大固定右上角作背景；文案分字体/色号 |
| Store consumable | 同上 + 径向半透明背景；按 feed/wash/groom 分色 |
| Store 永久商品 | Breed / Outfit / Stage board 卡片同风格 |
| Store 空框 | Stage backgrounds 左下角多出一个只有边框的空块 |
| Coat 玩法 | 互动时清洁值小幅下降；清洁值越低降得越多；下限 0 |

## 已完成

### 1. Sanctuary 顶栏紧凑 + 等高

**改动**

- `SimTimeDecor.vue`：单行 `图标 + HH:MM`，去掉 Active 文案与底部进度条（title 保留时段说明）
- `StageBoardSwitcher.vue`：去掉 Board 文案与 image 图标，仅缩略图 + chevron
- `.sanctuary-stage` 定义 `--stage-chip-h: 28px`、`--stage-chip-border: 1.5px`
- `.sim-time-decor` / `.stage-hint` / `.stage-board-switch__trigger` 统一固定高度与 pill 边框

**模拟时间小数 bug**

- `simTime.ts`：`minute = Math.floor(dayMin % 60)`，修复 `13:57.61999…` 显示

**关键路径**：`h5/src/components/SimTimeDecor.vue`、`StageBoardSwitcher.vue`、`h5/src/styles/game.css`、`h5/src/lib/simTime.ts`

### 2. 四动作卡片（Feed / Bath / Pet / Groom）

- 去掉居中 `icon-ring`；`FaIcon` 作 `.action-tile__bg-icon`（~3.75rem，opacity ~0.08–0.10，右上旋转）
- 文案左下对齐；badge 改左上
- 分卡片字体：Fredoka / Quicksand / Comfortaa / Baloo 2 + Nunito 副文案；Google Fonts import 扩展

**关键路径**：`SanctuaryView.vue`、`game.css`（`.action-deck` / `.action-tile--*`）

### 3. Store Snack / Clean 列表 item

- 去掉 `snack-card__icon-wrap`；`snack-card__bg-icon` + `snack-card__shine`
- `::before` 双层径向半透明渐变（右上主光 + 左下辅光）；`snack-card--feed|wash|groom` 分色
- **根因修复**：`.store-page .game-panel:not(.snack-card)` — 原先 `.store-page .game-panel` 纯色背景 **覆盖** 卡片 radial，导致渐变不可见

**关键路径**：`StoreView.vue`、`game.css`（`.snack-card*`）

### 4. Store 永久商品（Breed / Outfit / Stage board）

- 同 snack 水印 + radial；`cosmetic-card--breed|outfit|board` 分色
- Breed 保留小 swatch；Stage board 保留迷你 `StageBoardBackdrop` preview
- `.store-page .game-panel:not(.cosmetic-card)` 排除永久商品卡

### 5. Stage backgrounds 左下角空框

**根因**：`store-masonry` 使用 `column-count: 2` + 卡片高度不一 → WebKit 多列 **拆卡**，残留只有边框的 fragment。

**修复**：`.store-masonry` 改为 `display: grid; grid-template-columns: repeat(2, minmax(0, 1fr))`；子项 `inline-flex` → `flex`；board preview 强制 `position: relative`

### 6. Coat 互动衰减（玩法）

**规则**（`data.ts` → `applyInteractionCoatWear`）：

```ts
wear = max(1, round(0.5 + (100 - coat) * 0.035))
stats.coat = clamp(stats.coat - wear)
```

| 清洁值 | 约 wear |
|--------|---------|
| 100 | 1 |
| 50 | 2 |
| 0 | 4（已为 0 则保持） |

**挂载点**：`applyTouchAction`、`consumeCareItem`、`applyMicReaction`（peakDb ≥ 40 有回应时）；wash/groom 先 wear 再叠加正向 coat，净效果仍加分。

## 验证

- `cd Meowio/h5 && npm run build` ✅（会话内多次）

## 未做 / 后续

- 未 git commit（用户未要求）
- Store IAP / VIP 区未套用 snack 卡片风格（用户未提）
- Coat wear 数值未暴露 UI 文案（仅 stat 条反映）

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
