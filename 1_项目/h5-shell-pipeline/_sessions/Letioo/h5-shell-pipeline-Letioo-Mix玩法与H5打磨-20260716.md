# Letioo — Mix 玩法与 H5 打磨

> 日期：2026-07-16  
> 包：`output/Letioo-Swift/Letioo` · `h5_swift_shell` · Letter Brew Mix 页

## 背景

联调 Letter Brew Mix 页：开发开挂提示、字母盘可玩性、交互音效、布局疏朗化、底部 Tab 与 Mood 切换器美化。

## 关键结论

### 1. H5 调试必须走 Vite LAN，不是本地 HTML

| 项 | 说明 |
|----|------|
| 现象 | 改 `ios/Letioo/Letioo.html` 模拟器无变化 |
| 根因 | 壳硬编码 `h5EntryUrl` → `http://<LAN>:5174/`（编组 B 约定） |
| 修复 | 只改 `h5/src/**`；`cd h5 && npm run dev`；必要时 `./run.sh h5-post <包> --sync-dev-url` |
| 参考 | [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL]] |

### 2. Dev Mix 提示（纯 H5 层）

| 项 | 说明 |
|----|------|
| 开关 | `import.meta.env.DEV`（`h5/src/lib/h5Dev.ts`） |
| 能力 | `findWordsFromTray()` 列出可拼词；点击自动填入 |
| 标记 | UI 包在 `H5_PLAZA_DEV_ENTRANCE_*` 内，部署前 `strip_plaza_dev_entrance` 剥离 |
| 文件 | `MixView.vue` · `dictionary.ts` |

### 3. 字母盘「有限自由」保底

| 项 | 说明 |
|----|------|
| 问题 | 纯随机 26 字母 → 常无元音、Q/X/Z 堆叠，整盘无词典命中 |
| 策略 | Mood 锚定词 1–2 个 + 英文词频填充 + 校验 `findWordsFromTray` ≥1 |
| 文件 | `dictionary.ts` → `buildLetterPool()` |

### 4. 交互：撤回 + 音效

| 项 | 说明 |
|----|------|
| 撤回 | `Undo` 按钮；`cup` 存 `{ letter, trayIdx }` 精确归还 |
| 音效 | `scripts/gen-mix-sfx.mjs` 生成 WAV → `mixSfxData.ts`（base64）→ `mixSfx.ts`（Web Audio） |
| 构建 | `npm run gen:sfx`；`build` 前置执行 |
| 注意 | **无独立 .wav 文件**；单文件 H5 内联 ~127KB；iOS 需用户手势 `primeMixSfx()` |

### 5. 布局与导航美化

| 区域 | 改动 |
|------|------|
| 页面留白 | `page-scroll` 左右 20px；区块 margin 14–18px |
| 酒杯区 | `cup-stage` 水平 padding；`cup-glass-zone` flex 居中 |
| 字母盘 | 6×2 网格居中，`padding: 18px 24px` |
| TabBar | 圆角顶栏 + 图标粘土底座 + 选中渐变上浮 |
| Mood 切换 | 分段轨道；**禁止 emoji**；选中=内嵌渐变 pill + 压印阴影（无 translateY 光晕） |

## 涉及文件（H5）

```
h5/src/views/MixView.vue
h5/src/lib/dictionary.ts
h5/src/lib/h5Dev.ts
h5/src/lib/mixSfx.ts
h5/src/lib/mixSfxData.ts   # gen 产物
h5/scripts/gen-mix-sfx.mjs
h5/src/components/TabBar.vue
h5/src/styles/game-ui.css
```

## 未提纯（单包）

- base64 音效内联方案 — 仅 Letioo Mix 使用，暂留 `_sessions`
- Mood 分段控件无 emoji — 产品约束，非跨项目坑

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 编组 B：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL]]
- 对照：[[1_项目/h5-shell-pipeline/_sessions/Seriyy/h5-shell-pipeline-Seriyy-TabBar等宽防挤压与收高-20260715]]
