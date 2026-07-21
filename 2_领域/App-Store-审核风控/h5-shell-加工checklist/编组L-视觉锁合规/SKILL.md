---
name: check-h5-shell-visual-lock
description: >-
  带壳 H5 产包后加工 **编组 L（一体）**：H5 / Native 是否按 **本包视觉锁.json** 与 preview 定稿落地
  （colorTokens · ambientCanvas · 字体 · Tab 预览结构 · theme 漂移）。
  触发词：「视觉锁」「visual lock」「视觉要求」「编组 L」「theme 漂移」「primary 不一致」。
---

# 编组 L · 视觉锁合规

> **本编组子项禁止拆开单独加工。**  
> 路径约定见主 [[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL|SKILL]]。

## 编组目标（一次走完）

| 子项 | 产出 |
|------|------|
| 视觉锁文件 | `本包视觉锁.json` 含 colorTokens / componentSelection / ambientCanvas / designerDeckSelections |
| H5 token | `h5/src/styles/global.css` `--{prefix}-*` 与视觉锁 primary / backgroundDark **数值一致** |
| Ambient | `App.vue` 落地 `setAmbientScene` / `u-{prefix}-ambient` / `data-{prefix}-scene` |
| 字体 | 视觉锁 heading/body 字体在 `global.css` 或 `index.html`（Google Fonts）可见 |
| Preview 保真 | Tab 根视图含 `PREVIEW-IMPL:locked`；preview-approved 色不与 canonical 漂移 |

> **与编组 A 分工**：编组 A 负责 AppIcon / Launch **真图**与 shellReady；编组 L 负责 **全站 token / 氛围 / 预览结构** 与视觉锁对齐。

---

## 自动化检测（推荐）

```bash
cd h5-shell-pipeline
./run.sh h5-post output/{AppName}-Swift/{AppName}
# 或 OC / Flutter 壳：
./run.sh h5-post output/{AppName}-OC/{AppName}
```

`h5-post` 已内置 `collect_h5_visual_lock_violations`；违规行前缀 **`visual:`**。

单独跑 gate：

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_visual_lock_gate import collect_h5_visual_lock_violations
ws = Path('output/{AppName}-Swift/{AppName}')
for i in collect_h5_visual_lock_violations(ws):
    print(i)
"
```

---

## 人工补充 rg（自动化未覆盖时）

```bash
# 视觉锁核心字段
python3 -c "import json; d=json.load(open('<工作区>/本包视觉锁.json')); print(d.get('colorTokens',{}).get('primary'), d.get('ambientCanvas',{}).get('motifKey'))"

# CSS token 与锁对齐
rg -- '--[a-z]+-primary|--[a-z]+-bg' <工作区>/h5/src/styles/global.css

# Ambient / 预览锁
rg 'setAmbientScene|u-[a-z]+-ambient|PREVIEW-IMPL:locked' <工作区>/h5/src

# 禁止满屏硬编码品牌色（须 var(--{prefix}-*)）
rg '#[0-9A-Fa-f]{6}' <工作区>/h5/src/views --glob '*.vue' | rg -v 'var\(--'
```

---

## 判定表

| 检查 | ❌ | ✅ |
|------|----|----|
| 视觉锁 | 缺文件 / 无 primary / 无 ambientCanvas | 完整 V2 字段；与 `视觉蓝图.md` Selection 一致 |
| primary | CSS `#2563EB` 锁 `#EA580C` | light/dark `--{prefix}-primary` = 锁 primary |
| 深底 | dark `--{prefix}-bg` ≠ backgroundDark | 与锁 `backgroundDark` 或 dark.background 一致 |
| Ambient | App.vue 无 scene 切换 | `ambientCanvas.scenes` 路由有对应 `setAmbientScene` |
| Tab 预览 | HubView 无 `PREVIEW-IMPL:locked` | 三 Tab 根视图结构 marker ≥ 预览 canonical |
| 字体 | 锁写 Poiret One 但 H5 仍系统 sans | Google Fonts / `@font-face` 与锁一致 |
| Theme 块 | 无 `THEME:pipeline` 或重复块 | 单块 auto-synced + `color-scheme: light dark` |

---

## 产包后视觉收口（Palioy / Somaoo · 20260721）

> 双包共性：token 对齐后仍「主题贴合不够 / 内容过多 / 导出≠预览」。编组 L 在 gate 通过后仍须人工收口。

### 1. 主题贴合与亮点

| ❌ | ✅ |
|----|----|
| 灰土默认底、乱配色、与 motif 无关的装饰抢戏 | 一眼能看出主题（色/星空/色彩猎人等） |
| Tab1 无亮点、堆砌控件 | 主 Tab **一个英雄焦点** + 少量支撑信息 |
| 背景遮罩过深、氛围图看不见 | 遮罩 opacity 可调；图可见且不抢主内容 |

### 2. 内容收敛

| ❌ | ✅ |
|----|----|
| 多视图并列、信息过载、间距一会多一会少 | 合并展示；间距有章法；重点突出 |
| 表单焦虑式详情 | 详情以展示为主，可合并的字段合并 |

### 3. 导出 = 预览

| ❌ | ✅ |
|----|----|
| 预览正常、导出比例崩 / 图看不见 | 导出与预览 **同构图同比例** |
| 导出再缩放尺寸导致文案变形 | **按预览实际像素导出**；Standard/HD 用代码策略区分质量，勿二次改布局尺寸 |

验收：主 Tab 截图 vs 导出产物并排对比，比例与文案位置一致。

---

## 修复顺序

1. 读 `本包视觉锁.json` + `skill-adapt/preview-approved-colors.json` + `视觉蓝图.md`
2. 同步 CSS token（勿手改 THEME 块内数值）：
   ```bash
   PYTHONPATH=scripts python3 -c "
   from pathlib import Path
   from batch.h5_theme_tokens import sync_h5_global_theme
   sync_h5_global_theme(Path('<工作区>'), write=True)
   "
   ```
3. 补 `App.vue` ambient scene 表（对齐锁 `ambientCanvas.scenes`）
4. Tab 根视图补 `<!-- PREVIEW-IMPL:locked -->` 与 preview marker 结构
5. `cd <工作区>/h5 && npm run build:deploy`
6. 重跑 `./run.sh h5-post <工作区>` 至无 `visual:` 违规
7. **人工收口**：主题贴合 + Tab 收敛 + 导出=预览（见上节）

---

## 同批 commit 建议

```
fix(visual): 对齐视觉锁 token / ambient / 预览结构
```

---

## 导航

- 编排：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 编组 A（品牌真图）：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
