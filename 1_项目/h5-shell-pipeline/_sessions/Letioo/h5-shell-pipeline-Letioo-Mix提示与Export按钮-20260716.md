# Letioo · Mix 提示功能 · Export 按钮 · 学习翻卡弹窗（20260716）

> 包：`output/Letioo-Swift` · batch TEST-0714 · 会话类型：H5 玩法/UI 迭代

## 背景

同会话前半段顺带回答了流水线第八步提示词；主体为 Letioo Mix 页 dev 面板产品化、Export 页主按钮尺寸、Study Brew 弹窗水杯定位。

## 1. 流水线第八步提示词（答疑）

| 编号 | 步骤 id | 提示词模板 |
|------|---------|------------|
| 8 | `preview.tabs` | `prompts/h5_shell/phase_preview_tabs.txt` |
| 9 | `build.agent` | `phase_build_agent.txt` + 子模板拼接 |

`docs/H5壳功能文档深度标准.md` 写「step 8 = build.agent」为**旧编号**（`preview.tabs` 插入后 build.agent 为第 9 步）。

## 2. Export 页 SAVE IMAGE 按钮过大

| 项 | 说明 |
|----|------|
| **现象** | Export card 底部紫色按钮占半屏高 |
| **根因** | 全局 `.btn-clay { flex: 1 }`；`.export-page__scroll` 为纵向 flex，唯一主按钮被撑满剩余高度 |
| **修复** | `.export-save-btn { flex: 0 0 auto; }` |

文件：`h5/src/styles/game-ui.css`

## 3. Mix dev 面板 → 正式提示功能

### 3.1 经济与存储

- `FREE_HINT_ALLOWANCE = 3`，超额 `HINT_COIN_COST = 20` Letter Coins
- `PlayerWallet.freeHintRemaining` + `STORAGE.freeHintRemaining`
- `canHint()` / `consumeHint()` 模式对齐 `canExport()` / `consumeExport()`

文件：`h5/src/store/iapCatalog.ts` · `keys.ts` · `data.ts`

### 3.2 按钮与布局

- 探索 + 提示按钮叠放左上角（`.mix-action-rail--left`）
- **定位坑**：左侧栏同时带 `.mix-action-rail`（`right: 10px`）会横跨全宽并 `align-items: center` 居中 → 须 `right: auto` + `align-items: flex-start`
- 提示按钮点击时机：`trayActive` · 杯空 · 本托盘未用过 · 有可拼词 · 免费/余额足够 · `hintPhase === 'idle'`

### 3.3 提示流程

1. 点灯泡 → 面板内二次确认（免费次数 / 扣币文案）
2. Confirm → 假 loading「Brewing hint…」（~920ms）
3. 最多 **8** 个词逐个显现（~280ms 间隔）
4. 点词芯片 → **Study Brew** 弹窗（非直接填杯）

### 3.4 学习弹窗（Book 翻卡）

- `Teleport` 居中弹层；卡片正反面翻转（IPA · 语言 · 稀有度）
- 点 **Use this word** 后才 `applyHintWord()` 填入托盘
- 提示面板容器样式对齐 `cup-stage`（虚线边框 + 淡紫底）

文件：`h5/src/views/MixView.vue` · `game-ui.css` · `index.html`（`gcurc-mark-hint`）

## 4. Study Brew 弹窗水杯错位

| 项 | 说明 |
|----|------|
| **现象** | 卡片背面 `recipe-glass-body` 水杯偏上/偏位 |
| **根因** | 全局 `.recipe-glass-body` 带 `position:absolute; left:50%; transform:translateX(-50%)`；弹窗内只改 `position:relative` 未重置 `left/transform` |
| **修复** | 对齐 Book：`.mix-hint-learn-card__glass` 设 `position:relative` + 子级 `left:auto; bottom:auto; transform:none`，尺寸 40×52 |

## 5. 关键文件清单

```
Letioo/h5/src/views/MixView.vue
Letioo/h5/src/styles/game-ui.css
Letioo/h5/src/store/data.ts
Letioo/h5/src/store/iapCatalog.ts
Letioo/h5/src/store/keys.ts
Letioo/h5/index.html
```

## 6. 未做 / 后续

- `功能文档.md` 未补 BR-xx 提示规则（仅实现层落地）
- Settings 未展示 free hint 余额（Export 有 Free Exports 条）

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
