---
name: check-h5-shell-default-seed-data
description: >-
  带壳 H5 产包后加工 **编组 I**：iOS 用户首次打开后，主 Tab 列表页须有 1–3 条默认本地数据；
  需配图的业务字段须预置 bundled 资源图（Agent GenerateImage），OC/Swift 须 **photos/seed + data URL 展示链**（禁 WKWebView img 用 custom scheme）。
  禁 Welcome 灌数按钮（见编组 D）。触发词：「默认数据」「首发数据」「空态」「seed」「bootstrap」「seed 配图」「蓝底问号」。
---

# 编组 I · 默认首发数据

> **与编组 D 分工**：编组 D 禁 Welcome 上 Load demo / Try sample 等**按钮**；本编组要求**静默预置** localStorage 种子，用户过 Welcome 进 Hub 即见内容。  
> 对照 A 面：[[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]]（Flutter 用 demo_mock 脚本灌模拟器；H5 用 **bundled seed + 首次 bootstrap**）。

## 编组目标

| 子项 | 要求 |
|------|------|
| 首次 bootstrap | 仅安装后**第一次**写入；`Settings → Clear data` 后保持空态，**不**自动再灌 |
| 主 Tab 列表 | Hub / Runs / Insights 等**有列表的 Tab**：首次进入各有 **1–3 条**可读英文记录 |
| 配图字段 | `h5_oc_shell` / `h5_swift_shell`：磁盘真源 **`ios/{AppName}/SeedBundle/`**（Xcode Copy Bundle Resources；**固定目录名，非编组 J 动态混淆**，见 [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组J-命名规则合规/SKILL]]）；gate 仍用 `vaultAssetPath('seed_….jpg')` 校验 SeedBundle 有文件；**运行时展示路径**须为 **`photos/seed/{filename}`**（与用户 pickImage/takePhoto 同 Documents 布局，启动时 Native `ensureCopied()`）；H5 预览 **`resolvePhotoDisplayUrl` → readFile → `data:` URL** · **禁止** `<img src>` 回退 `{assetScheme}://` · **禁止** workspace 根 `assets/img/` 双份 · **禁止** `h5/assets/{prefix}_vault/` |
| 配图字段（Flutter） | `h5_shell`：可放 `h5/assets/{prefix}_vault/` 或 Flutter pubspec assets |
| 人像偏好 | 需人物图时：**欧洲年轻女性**、自然光、偏学术/生活方式；禁水印 DEMO、禁占位灰块 |
| 禁项 | Welcome 灌数 CTA · Hub「Import demo」类按钮 · 中文 seed 文案 |
| **iOS 侧真图齐全（20260721）** | 凡 seed / 品牌 / 氛围引用到的图，**必须在 `ios/{AppName}/`（SeedBundle / Assets）看得见**；禁止只放对话目录或 workspace 根 |

---

## iOS 工程缺图复核（Palioy / Somaoo）

| ❌ | ✅ |
|----|----|
| `SeedBundle/` 空或仍蓝底问号 / PLACEHOLDER | Agent 真出图写入 SeedBundle + Copy Bundle Resources |
| 图只在 `Desktop/对话` 或 workspace 外，工程内看不见 | 全部落 `ios/{AppName}/SeedBundle/` 或 Assets |
| 启动后列表有数据但无图 / 白图 | `photos/seed` 拷贝链 + `resolvePhotoDisplayUrl` 可出 data URL |

验收：Xcode 工程树能展开看到 seed 文件；冷启动主 Tab 图文齐全。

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
- workspace 根 **`assets/img/`** 或 **`{AppName}/assets/img/`** 仍有 seed 栅格图 → ❌（须仅 `ios/{AppName}/SeedBundle/`）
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
APP="{AppName}"
# OC/Swift：配图真源在 Native SeedBundle（非 workspace assets/img）
find <工作区>/ios/${APP}/SeedBundle -type f \( -name '*.png' -o -name '*.jpg' -o -name '*.webp' \) 2>/dev/null
# 禁止重复副本
test ! -d <工作区>/assets/img
test ! -d <工作区>/h5/assets/${PREFIX}_vault
rg 'vaultAssetPath|assets/img/' <工作区>/h5/src/store/defaultSeed.ts <工作区>/h5/src/store/data.ts
# Vite dev：public/assets/img 应软链到 SeedBundle
readlink <工作区>/h5/public/assets/img 2>/dev/null || true
```

判定：

- seed 引用了 `_vault/` 路径但磁盘无文件 → ❌
- 仍是 `PLACEHOLDER` / 纯色块 / 同 MD5 复制 → ❌

### 3b. OC/Swift seed 配图展示（Native + H5）

**背景**：相册/相机图走 `photos/item_*.jpg` + Bridge `readFile` → `data:` URL 可正常显示；若 seed 仍存 `assets/img/seed_*.jpg` 且 H5 回退 `{assetScheme}://local/...`，WKWebView 的 `<img>` 常出现**蓝底问号**（custom scheme 子资源不可靠）。xcodegen 还可能把 SeedBundle 文件**扁平复制**到 `.app` 根目录，仅查 `SeedBundle/` 子目录会读不到。

```bash
# H5：运行时路径与展示 helper
rg 'photos/seed/|SEED_.*VAULT|vaultAssetPath' <工作区>/h5/src/store/defaultSeed.ts
rg 'resolvePhotoDisplayUrl|isDisplayablePhotoUrl' <工作区>/h5/src/lib/vaultAsset.ts
rg 'resolvePhotoDisplayUrl' <工作区>/h5/src/views/ExportView.vue <工作区>/h5/src/views/LogbookView.vue

# Native：启动复制 + bundle 查找
rg 'ensureCopied|SeedAssets|BundleMedia' <工作区>/ios -g '*.swift'
rg 'ensureSeedAssets|readFile' <工作区>/ios -g '*Bridge*.swift'

# 反模式
rg 'memoryPhotoPath.*assets/img' <工作区>/h5/src/store/defaultSeed.ts   # 持久化勿用 assets/img
```

判定：

| 检查项 | 要求 |
|--------|------|
| seed 持久化 `memoryPhotoPath` / 同类字段 | **`photos/seed/{filename}`**，非 `assets/img/` |
| gate / checklist 引用 | 保留 `vaultAssetPath('seed_….jpg')` 或 `SEED_*_VAULT`，供 `h5_default_seed` 查 SeedBundle |
| `{App}SeedAssets.ensureCopied()` | WebView 初始化前执行；复制到 `Documents/photos/seed/` |
| `{App}BundleMedia` | 同时尝试 `.app/SeedBundle/`、`.app` 根、`assets/img/`、`resourceURL` 直读 |
| `resolvePhotoDisplayUrl` | Native 只返回 `data:` / `http(s):` / `blob:`；失败返回 `''`，**禁止** `{assetScheme}://` 给 `<img>` |
| 列表 / 详情预览 | 经 `isDisplayablePhotoUrl` 再渲染；详情页 memory 须 **hero 大图**（非 120px 缩略） |
| 迁移 | `migrateSeedMemoryPhoto()` 把旧 `assets/img/` 路径改到 `photos/seed/` |

真机/模拟器抽测：

1. **Logbook / 列表**：memory 缩略图正常，无蓝底问号  
2. **Save Snapshot / 详情**：顶部 memory **大图**可见  
3. 相册选图 / 拍照仍正常（回归）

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
3. 写入 **`ios/{AppName}/SeedBundle/seed_{slot}.jpg`**，并加入 Xcode **Copy Bundle Resources**（`project.yml` → `resources: ios/{AppName}/SeedBundle`）
4. 在 seed 用 **`photos/seed/seed_{slot}.jpg`** 作为运行时 `memoryPhotoPath`（或同类字段）；另保留 **`vaultAssetPath('seed_….jpg')`** 常量供 gate 校验 SeedBundle（**禁止**把 `assets/img/` 写入 localStorage · **禁止** base64 打进 `index.html`）
5. Vite dev：`h5/public/assets/img` 软链 → `../../../ios/{AppName}/SeedBundle`（流水线 `ensure_public_native_img_symlink`）
6. 跑编组 H：`python3 -m batch.image_compress <工作区>`（≤300KB）

### 步骤 4b：OC/Swift Native 配图链路（有 `<img>` 展示 seed 图时必做）

1. **`{App}SeedAssets.swift`**：`seedFilenames` 列出 SeedBundle 内文件；`ensureCopied()` 用 `{App}BundleMedia.data(forBundledFilename:)` 复制到 `photos/seed/{filename}`
2. **`{App}BundleMedia`**（通常在 FileVault 同文件）：除 `Bundle.main.url(forResource:subdirectory:)` 外，增加 `resourceURL` 直读（兼容 xcodegen 扁平进 `.app` 根）
3. **`WebBridgeHandler.handleReadFile`**：Documents 未命中时读 bundle；可按文件名再试 `data(forBundledFilename:)`
4. **`ensureSeedAssets` bridge**（可选）：H5 展示前可再调，与启动时 `ensureCopied()` 双保险
5. **WebView 初始化**：`setupWebView` 里 **`ensureCopied()` 早于 `loadFileURL`**

### 步骤 4c：H5 配图展示（有列表/详情 memory 图时必做）

1. **`vaultAsset.ts`**：`resolvePhotoDisplayUrl` 在 `isNativeShell()` 下优先 `readFile('photos/seed/…')` → `data:`；seed 场景先 `ensureSeedAssets`；**失败返回空串**，禁止 Native 预览回退 `{assetScheme}://`
2. **`isDisplayablePhotoUrl`**：仅 `data:` / `http(s):` / `blob:` 才绑 `<img src>`
3. **`defaultSeed.ts`**：`migrateSeedMemoryPhoto()` 把历史 `assets/img/` 路径迁移到 `photos/seed/`
4. **详情页**：Export / 等价详情用 **hero 大图**（约 50vh），勿把 memory 压在 120px 缩略区

参考：`h5-shell-pipeline` 模板 `h5_vite/src/lib/vaultAsset.ts`、`swift_shell/.../Bridge/*FileVault.swift`、`*SeedAssets.swift`；案例 Teavoo-Swift（2026-07-14）。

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

**有 seed memory 配图时额外验收**：

- Logbook（或等价列表）seed 条目缩略图可见  
- 点进 Save Snapshot / 详情：**大图**展示 memory，无蓝底问号  
- Settings → Clear data 后列表空态，**不**再自动灌 seed 图

---

## 提交信息

```
feat(h5): 首次打开预置默认本地数据与配图

- ensureBootstrapData on Welcome continue; bootstrap 仅首次写入
- Hub/Runs 各 1–3 条英文 seed；SeedBundle 配图 + photos/seed 运行时路径
- Native ensureCopied + resolvePhotoDisplayUrl(data URL)；详情 memory 大图
- 移除 Hub Import demo 按钮
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 编组 D：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组D-H5首屏合规/SKILL]]
- 编组 H：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组H-图片体积/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
