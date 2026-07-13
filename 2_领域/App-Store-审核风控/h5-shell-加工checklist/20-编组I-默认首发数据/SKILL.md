---
name: check-h5-shell-default-seed-data
description: >-
  带壳 H5 产包后加工 **编组 I（#20）**：iOS 用户首次打开后，主 Tab 列表页须有 1–3 条默认本地数据；
  需配图的业务字段须预置 bundled 资源图（Agent GenerateImage）。禁 Welcome 灌数按钮（见编组 D #17）。
  触发词：「默认数据」「首发数据」「空态」「seed」「bootstrap」。
---

# 20 默认首发数据 · 编组 I

> **与编组 D #17 分工**：#17 禁 Welcome 上 Load demo / Try sample 等**按钮**；本编组要求**静默预置** localStorage 种子，用户过 Welcome 进 Hub 即见内容。  
> 对照 A 面：[[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]]（Flutter 用 demo_mock 脚本灌模拟器；H5 用 **bundled seed + 首次 bootstrap**）。

## 编组目标

| 子项 | 要求 |
|------|------|
| 首次 bootstrap | 仅安装后**第一次**写入；`Settings → Clear data` 后保持空态，**不**自动再灌 |
| 主 Tab 列表 | Hub / Runs / Insights 等**有列表的 Tab**：首次进入各有 **1–3 条**可读英文记录 |
| 配图字段 | `h5_oc_shell` / `h5_swift_shell`：seed 指向 **`{AppName}/assets/img/`**（打进 Native 安装包 · `uhfnfasset://local/`）；**禁止** `h5/assets/{prefix}_vault/` |
| 配图字段（Flutter） | `h5_shell`：可放 `h5/assets/{prefix}_vault/` 或 Flutter pubspec assets |
| 人像偏好 | 需人物图时：**欧洲年轻女性**、自然光、偏学术/生活方式；禁水印 DEMO、禁占位灰块 |
| 禁项 | Welcome 灌数 CTA · Hub「Import demo」类按钮 · 中文 seed 文案 |

---

## 检测

### 1. 源码：bootstrap 与禁 demo 按钮

```bash
rg 'ensureBootstrap|bootstrapSeed|defaultSeed|_bootstrap_v1' <工作区>/h5/src
rg -i 'importDemo|loadDemo|seedDemo|Import Demo|Load demo' <工作区>/h5/src/views/HubView.vue <工作区>/h5/src/views/HubView.logic.ts
rg 'ensureBootstrap|bootstrapSeed' <工作区>/h5/src/views/WelcomeView.logic.ts <工作区>/h5/src/views/SplashView.vue
```

**流水线硬 gate（与 `dev.h5.gate` / `h5-post` 同源）**：

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_default_seed import collect_h5_default_seed_violations, requires_default_seed
p = Path('<工作区>')
print('requires_seed:', requires_default_seed(p))
for i in collect_h5_default_seed_violations(p):
    print(i)
"
```

判定：

- 产品含 **演示数据 / 静默预置** 或路由为 Welcome + Hub/Runs 列表型，但 gate 报错 → ❌
- 无 `defaultSeed.ts` 或 Welcome `continueFlow` 未调 `ensureBootstrapData()` → ❌
- `Settings.clearData` 未写入 `BOOTSTRAP_KEY`（清空后会再灌数）→ ❌
- seed 引用 `h5/assets/{prefix}_vault/` 但磁盘无图 → ❌（**OC/Swift 壳**：该目录本身禁止存在）
- `h5/assets/{prefix}_vault/` 或 `h5_site/**/assets/{prefix}_vault/` 有栅格图 → ❌（OC/Swift 须 Native bundle）
- Hub 仍有 `Import Demo` / `importDemo` → ❌
- Welcome 调 `seedDemoData` → ❌（归编组 D）

### 2. seed 定义与条数

```bash
SEED="<工作区>/h5/src/store/defaultSeed.ts"
test -f "$SEED" || SEED="<工作区>/h5/src/store/data.ts"
rg 'buildDefault|defaultPlans|defaultRuns|PLANS|RUNS' "$SEED"
```

Agent 读 seed 模块，确认：

| 页面 | 存储键 | 首次条数 |
|------|--------|----------|
| Hub 草稿 | `{prefix}_plans_v1` | 1–3 |
| Runs | `{prefix}_runs_v1` | 1–3 |
| Insights | 派生自 runs | ≥1 run 即可 |

### 3. 配图资源

```bash
PREFIX="{上一步前缀}"
# OC/Swift：配图在 Native 安装包
find <工作区>/{AppName}/assets/img -type f \( -name '*.png' -o -name '*.jpg' -o -name '*.webp' \) 2>/dev/null
# Flutter 遗留路径（OC/Swift 禁止）
test ! -d <工作区>/h5/assets/${PREFIX}_vault
rg 'vaultAssetPath|assets/img/' <工作区>/h5/src/store/defaultSeed.ts <工作区>/h5/src/store/data.ts
```

判定：

- seed 引用了 `_vault/` 路径但磁盘无文件 → ❌
- 仍是 `PLACEHOLDER` / 纯色块 / 同 MD5 复制 → ❌

### 4. 英文 gate（可选）

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_ui_copy import collect_h5_demo_seed_cjk_violations
for i in collect_h5_demo_seed_cjk_violations(Path('<工作区>')):
    print(i)
"
```

---

## 修复（Agent 必做）

### 步骤 1：梳理 Screen Inventory 主 Tab

读 `本包ScreenInventory.json` 或 `h5/src/router/index.ts`，列出 `meta.tab === true` 的路由及对应列表数据源。

### 步骤 2：写 `defaultSeed.ts`

```ts
// h5/src/store/defaultSeed.ts — 示例结构
export const BOOTSTRAP_KEY = '{prefix}_bootstrap_v1';

export function ensureBootstrapData(): void {
  if (localStorage.getItem(BOOTSTRAP_KEY)) return;
  if (loadPlans().length || loadRuns().length) return;
  savePlans(buildDefaultPlans());  // 1–3 条
  saveRuns(buildDefaultRuns());    // 1–3 条
  localStorage.setItem(BOOTSTRAP_KEY, 'true');
}
```

- 文案对齐产品文档 `业务流程总结` / `演示数据` 表（英文化）
- 每条 plan/run 字段完整、可点进详情

### 步骤 3：挂载 bootstrap

在 **Welcome `continueFlow`**（首选）调用 `ensureBootstrapData()`；**Hub `onMounted` 可作兜底**（用户已走过 Welcome 时补灌）。**勿**在 Welcome 模板加按钮。

流水线模板已固化：

- `data/static/templates/h5_vite/pages/welcome.logic.ts.tpl` — Continue 内调 `ensureBootstrapData()`
- `data/static/templates/h5_vite/src/store/defaultSeed.ts.tpl` — 缺模块时 `sync_h5_page_scaffold` 自动落盘
- `data/static/templates/h5_vite/pages/settings.logic.ts.tpl` — `clearData` 写入 `BOOTSTRAP_KEY`

### 步骤 4：生成配图（需图时）

对 seed 中每个图片 slot：

1. 读 `本包视觉锁.json` `colorTokens` / `assetBrief` 定风格
2. **GenerateImage** 逐张生成（禁 Pillow 纯色占位、禁 `cp` 同图）
3. 写入 **`{AppName}/assets/img/seed_{slot}.jpg`**，并加入 Xcode **Copy Bundle Resources**
4. 在 seed 用 `vaultAssetPath('seed_….jpg')`（**禁止** `h5/assets/{prefix}_vault/` · **禁止** base64 打进 `index.html`）
5. 跑编组 H：`python3 -m batch.image_compress <工作区>`（≤300KB）

**人像 prompt 要点（欧洲年轻女性）**：

```
European woman in her early 20s, natural makeup, soft daylight,
university campus or modern study setting, professional lifestyle photo,
no text overlay, no watermark, photorealistic, 3:4 portrait
```

按产品调性调整场景（演讲排练 / 社交 / 健康等），**禁止**露骨或审核敏感构图。

### 步骤 5：删 Hub demo 入口

移除 `Import Demo Script` 按钮与 `importDemo` handler；保留 `New Rehearsal Plan` 等业务 CTA。

### 步骤 6：验收

```bash
cd <工作区>/h5 && npm run build:deploy
```

冷启动路径：Splash → Welcome（勾选）→ Hub **须见 1–3 草稿**；Runs Tab **须见 1–3 run**；Insights 有 KPI。

---

## 提交信息

```
feat(h5): 首次打开预置默认本地数据与配图

- ensureBootstrapData on Welcome continue; bootstrap 仅首次写入
- Hub/Runs 各 1–3 条英文 seed；vault 配图 GenerateImage
- 移除 Hub Import demo 按钮
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 编组 D：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/09-编组D-H5首屏合规/SKILL]]
- 编组 H：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/19-编组H-图片体积/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
