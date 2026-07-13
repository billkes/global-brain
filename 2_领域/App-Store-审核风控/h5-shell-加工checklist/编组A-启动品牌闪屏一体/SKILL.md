---
name: check-h5-shell-boot-brand-bundle
description: >-
  带壳 H5 产包后加工 **编组 A（一体，禁止拆开）**：**AppIcon 真图 + Launch 启动图真图**（均须 Agent 按视觉锁生成）、
  启动 Veil 时序、shellReady 撤 Veil。Launch/Retry 须深浅主题兼容。流水线占位仅为产包兜底。
  触发词：「AppIcon」「Launch 真图」「启动闪屏」「shellReady」「Veil」「编组 A」。
---

# 编组 A · 启动品牌闪屏一体

> **本编组子项禁止拆开单独加工。**  
> 路径约定见主 [[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL|SKILL]]。

## 编组目标（一次走完）

| 子项 | 产出 |
|------|------|
| AppIcon 真图 | `AppIcon.appiconset` 1024×1024；**Agent 按视觉锁生成**；**非** PLACEHOLDER / 非厂包 104895B |
| Launch 启动图真图 | **Agent 按视觉锁生成** 1125×2436 PNG；**仅** Native `*launch*.imageset` + `LaunchScreen` 引用同图；**非** PLACEHOLDER / 非厂包 192901B |
| 启动加载时序 | LaunchScreen → Veil（同图续接）→ 透明 WebView → H5 双 rAF → **shellReady** → 撤 Veil |
| Bridge shellReady | H5 调用 + Native 撤 Veil；**禁止** `onPageFinished` 当首屏信号 |

> **铁律**：加工阶段 **AppIcon 与 Launch 启动图均须生成真图**（GenerateImage 或等价出图），禁止沿用流水线/厂包占位图提审。

**默认深色主题**；Launch / Veil / offline **Retry** 须同时兼容 **浅色 + 深色**（见下方「深浅主题」专节）。

---

## 图片尺寸（硬性，生成前必读）

> 加工阶段 **AppIcon 与 Launch 启动图均须按视觉锁生成真图**；流水线占位图尺寸正确也不可直提。

| 资源 | 像素（宽×高） | 格式 | 写入路径 |
|------|---------------|------|----------|
| **Logo / AppIcon** | **1024 × 1024** | PNG（无 alpha 亦可；勿 JPEG） | `<native>/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png`（及同 set 各 slot） |
| **启动图 / Launch** | **1125 × 2436** | PNG | **唯一真源**：`<native>/Assets.xcassets/*launch*.imageset/launch_placeholder.png` |

**登记字段**（`本包登记信息.json` / `register.json`）：

```text
launchPlaceholderAsset: native:Assets.xcassets/launch_placeholder.imageset/launch_placeholder.png
```

**规则**

| 必须 | 禁止 |
|------|------|
| **AppIcon + Launch 均须生成真图**（同 motif、同视觉锁主色） | 沿用 PLACEHOLDER / 厂包直拷 / 仅改尺寸不重新出图 |
| 导出前画布即为上表尺寸（勿靠 Xcode / 浏览器缩放凑数） | 任意非 1024 方图当 AppIcon |
| Launch **只写 Native imageset**；`LaunchScreen` 引用同名资源 | 在 `h5/assets/{prefix}_launch/` 再留副本 |
| 编组 H 压图后 **复测** 尺寸不变（仅体积变） | 为体积缩放 Launch 像素 |

**尺寸检测（macOS）**

```bash
APPICON=$(find <工作区> -path '*/AppIcon.appiconset/AppIcon-1024.png' ! -path '*/build/*' | head -1)
LAUNCH=$(find <工作区> -path '*launch*imageset/launch_placeholder.png' ! -path '*/build/*' | head -1)
PREFIX=$(jq -r '.codeAntiCorrelation.dartCodePrefix' <工作区>/本包登记信息.json)
LEGACY_H5=<工作区>/h5/assets/${PREFIX}_launch/launch_placeholder.png

sips -g pixelWidth -g pixelHeight "$APPICON" | rg 'pixelWidth|pixelHeight'   # 期望 1024 / 1024
sips -g pixelWidth -g pixelHeight "$LAUNCH" | rg 'pixelWidth|pixelHeight'     # 期望 1125 / 2436
test ! -f "$LEGACY_H5" && echo OK_no_legacy_h5_launch || echo FAIL_legacy_h5_launch
jq -r '.launchPlaceholderAsset' <工作区>/本包登记信息.json   # 须 native:Assets.xcassets/...
```

| 检查 | ❌ | ✅ |
|------|----|----|
| AppIcon | 非 1024×1024 / 缺 `AppIcon-1024.png` / PLACEHOLDER / 厂包 104895B | 真图生成、恰好 1024×1024、视觉锁配色 |
| Launch 启动图 | 非 1125×2436 / 缺 imageset / PLACEHOLDER / 厂包 192901B | 真图生成、恰好 1125×2436、深浅主题可读 |
| 冗余 H5 副本 | `h5/assets/{prefix}_launch/` 仍存在 | 已删除；登记为 `native:` URI |

---

## 深浅主题（Launch 图 + Veil + Retry，必做）

> Native 侧：**一张** Launch PNG + `ApplyLaunchTheme` 动态 token；浅色下 Veil **降 alpha** 露出 `LAUNCH_L_*` 底色。  
> 加工时 **Launch 图与 Retry UI 须在同一视觉锁下成对验收**，各测一遍 Light / Dark。

### 生成前：读齐两套 token

```bash
# :root（浅）+ prefers-color-scheme: dark（深）
grep -E '^\s*--|prefers-color-scheme' <工作区>/h5/src/styles/global.css | head -60
jq '.colorTokens' <工作区>/本包视觉锁.json
```

须提取并用于构图 / Native 占位符：

| token 用途 | 深色 `LAUNCH_D_*` | 浅色 `LAUNCH_L_*` |
|------------|-------------------|-------------------|
| 背景 | `--{prefix}-bg`（dark 块） | `--{prefix}-bg`（:root） |
| 前景 / 标题 | `--{prefix}-fg` | 同上 light |
| 主色 / gauge | `primary` / `accent` | 同品牌色，浅底上对比度 ≥4.5:1 |
| Retry 面板 | sheet / on-muted / scrim | 同结构，浅色系 |

流水线 `native_launch_style.py` → `launch_style_values()` 从 `global.css` 写入 HostController 的 `{{LAUNCH_D_*}}` / `{{LAUNCH_L_*}}`。

### Launch 1125×2436 构图原则（**一张图，两主题都能看**）

| 必须 | 禁止 |
|------|------|
| 以 **视觉锁主色 + motif** 为中心；深色底为 **默认**（与 `PrefersDarkLaunch` 默认 dark 一致） | 仅按深色设计、浅色下糊成一片 |
| 浅色模式：Native `Veil.alpha ≈ 0.46`，底下铺 `LAUNCH_L_BG` — PNG 边缘/大色块须与浅底 **不打架** | 纯黑满幅 + 硬边；浅色下露馅 |
| 品牌 gauge / lettermark 在 **深底、浅底** 上均可辨认（描边/留白/降饱和均可） | 白字仅适合深底、黑字仅适合浅底 |
| AppIcon 与 Launch **同 motif 同主色**（Icon 可略饱和，Launch 略留呼吸） | App 一套色、Launch 另一套 |

**推荐做法**（择一或组合）：

1. **深底主图 + 中性 motif**：深色 `#backgroundDark` 为画布；gauge/Logo 用 primary，周围留 quiet 渐变，浅底下靠 alpha 混合仍可读。  
2. **中心品牌区 + 四周渐隐**：中间 motif 清晰，四角向背景色渐隐，减少浅色 semi-transparent 时的脏边。  
3. **不必出两张 PNG**：**Native 只保留一份**；靠 Native token + Veil alpha 适配浅色。

写入路径不变（**仅 Native**）：

- `<native>/Assets.xcassets/*launch*.imageset/launch_placeholder.png`
- `design_assets/` 可留母版备份；**勿**再 copy 到 `h5/assets/`

### Veil + Retry Native UI（非静态图，跟 token 走）

Retry **不是**再出一张图；HostController 动态色：

| 组件 | 深色 | 浅色 |
|------|------|------|
| Veil 背景 | `LaunchBg` → `LAUNCH_D_BG`；alpha **1.0** | `LaunchBg` → `LAUNCH_L_BG`；Veil alpha **≈0.46** |
| Gauge track / fill | `LaunchFg` + `LaunchPrimary` | 同逻辑，读 `LAUNCH_L_*` |
| Retry scrim | `LaunchScrim` | 同结构 |
| Retry 卡片 | `LaunchSheet` + `LaunchFg` 标题 + outline `LaunchPrimary` | 同结构 |
| 系统切换 | `traitCollectionDidChange` → **`ApplyLaunchTheme`** | 必测 |

检测：

```bash
rg 'ApplyLaunchTheme|traitCollectionDidChange|PrefersDarkLaunch|LaunchScrim|LaunchSheet' \
  <工作区> --glob '*HostController.m'
rg 'Connection issue|VeilSpinner|BrandPink|colorWithRed:0\.925' <工作区> --glob '*HostController.m' && echo FAIL
```

| 检查 | ❌ | ✅ |
|------|----|----|
| Retry | 写死粉色/紫色/通用 Copy | `{App} offline` + 主题化 outline Try again |
| 主题 | 无 `ApplyLaunchTheme` | D/L token 齐全；切换系统外观即时生效 |
| Launch 图 | 仅 Dark 能看 | Light / Dark 冷启动均无黑屏、无违和色块 |

### 验收（编组 A 必做，各 1 次）

1. 模拟器 **Dark**：冷启动 → Veil 续接 LaunchScreen → shellReady；断网出 Retry，按钮/卡片可读。  
2. 模拟器 **Light**：同上；Veil 半透明 + 浅底融合正常，Retry 面板非「漂白的灰卡片」。  
3. 系统设置切换外观 **不杀进程** 再进 Retry（若有入口），颜色仍跟 token。

---

## 阶段 0 · 读视觉锁（生成前）

```bash
jq '.appName, .colorTokens, .packageTokenOverrides' <工作区>/本包视觉锁.json
jq '.h5EntryUrl, .codeAntiCorrelation.dartCodePrefix' <工作区>/本包登记信息.json
head -80 <工作区>/h5/src/styles/global.css   # :root + prefers-color-scheme: dark（两套 token 必读）
```

提取：`appName`、`primary` / `accent`、**light + dark** 的 `--{prefix}-bg` / `--{prefix}-fg` / `backgroundDark`、`dartCodePrefix`。

---

## 阶段 1 · 生成真图（AppIcon + Launch，替代 PLACEHOLDER）

**原则**：同一套品牌视觉 **生成两张真图** — **AppIcon 1024×1024** + **Launch 启动图 1125×2436**；Launch 一张 PNG 须深浅主题均可读（见上节）。

1. **AppIcon 真图 1024×1024**
   - **画布硬性 1024×1024**（见上节「图片尺寸」）
   - **Agent GenerateImage**（或等价）按视觉锁主色 + 产品名生成（lettermark 或简约 gauge 意象，与 H5 Splash 一致）
   - iOS 18+ 可随系统 tint；仍保持品牌主色可辨
   - 写入 `<native>/Assets.xcassets/AppIcon.appiconset/` 全部 slot（至少 1024 universal）
   - **禁止**：厂包直拷（≈104895B）、水印 `PLACEHOLDER` 提交提审

2. **Launch 启动图真图 1125×2436（深浅兼容）**
   - **画布硬性 1125×2436**（见上节「图片尺寸」）
   - **Agent GenerateImage**（或等价）按视觉锁生成；与 AppIcon **同 motif**；默认按 **dark 画布** 导出，并验证 light 下（Veil alpha≈0.46 + `LAUNCH_L_BG`）仍协调
   - **仅写入** `<native>/Assets.xcassets/*launch*.imageset/launch_placeholder.png`
   - 同步 `launchPlaceholderAsset` 为 `native:Assets.xcassets/launch_placeholder.imageset/launch_placeholder.png`
   - 删除遗留 `h5/assets/{prefix}_launch/`（`h5-post --fix` 会自动清理）
   - **禁止**：厂包直拷（≈192901B）、PLACEHOLDER、H5 目录留副本、仅缩放 AppIcon 凑 Launch

3. **Native Veil / Retry token**
   - 跑 `lock.dimensions` 或 `sync_oc_host_launch_ui`，确保 `LAUNCH_D_*` / `LAUNCH_L_*` 来自 `global.css`
   - Retry 禁止硬编码色；须走 `ApplyLaunchTheme`

4. **体积**
   - 生成后单张 ≤300KB（编组 H）；**AppIcon / Launch 禁止缩放像素**，须用 `pngquant` 或流水线 `image_compress` 的 dimension-locked 路径
   - 1125×2436 Launch 保尺寸压缩后仍可能略超 300KB（可接受；**禁止**为体积缩小到非 1125×2436）

**流水线兜底**：`h5-post --fix` 仍可能写 PLACEHOLDER — 本编组 **加工时必须覆盖**。

---

## 阶段 2 · Native Launch 检测

```bash
cd h5-shell-pipeline
./run.sh h5-post <工作区>
NATIVE_LAUNCH=$(find <工作区> -path '*launch*imageset/launch_placeholder.png' ! -path '*/build/*' | head -1)
PREFIX=$(jq -r '.codeAntiCorrelation.dartCodePrefix' <工作区>/本包登记信息.json)
test ! -f "<工作区>/h5/assets/${PREFIX}_launch/launch_placeholder.png"
find <工作区> -path '*/AppIcon.appiconset/*.png' ! -path '*/build/*'
rg 'launch_placeholder|LaunchPlaceholder' <工作区> --glob '*.{storyboard,m,swift}'
jq -r '.launchPlaceholderAsset' <工作区>/本包登记信息.json
```

| 检查 | ❌ | ✅ |
|------|----|----|
| AppIcon | 缺 PNG / 非 **1024×1024** / 104895B / 含水印 PLACEHOLDER | 真图生成、**1024×1024**、视觉锁配色 |
| Launch 启动图 | 非 **1125×2436** / 缺 imageset / 192901B / PLACEHOLDER | 真图生成、**1125×2436**、深浅主题可读 |
| 登记 URI | 仍为 `assets/{prefix}_launch/...` | `native:Assets.xcassets/...` |
| 冗余 H5 副本 | `h5/assets/{prefix}_launch/` 存在 | 已删除 |
| Launch 深浅主题 | 仅 Dark 能看 / Light 下脏边或不可读 | Dark + Light 冷启动均 ✅ |
| LaunchScreen | 未引用 `launch_placeholder` | storyboard 已绑 |
| 厂包占位 | AppIcon 104895B 或 Launch 192901B 未替换 | 两张均已换为视觉锁真图 |

---

## 阶段 3 · 时序与 shellReady（与上图同批验收）

```bash
rg 'setTimeout\s*\(\s*boot' <工作区>/h5/src && echo FAIL
rg 'shellReady' <工作区>/h5/src
rg 'shellReady|DropVeil|ApplyLaunchTheme|VeilCaption' <工作区> --glob '*HostController.m'
rg 'Connection issue|VeilSpinner|BrandPink' <工作区> --glob '*HostController.m' && echo FAIL
```

| 检查 | ❌ | ✅ |
|------|----|----|
| H5 boot | `setTimeout(boot` | Splash 双 rAF → `bridgeCall('shellReady')` |
| Native Veil | 通用 Loading 卡片 / 粉 Retry | gauge + D/L 主题 Retry；`shellReady` 撤 Veil |
| 首屏信号 | 仅 `didFinishNavigation` 撤 Veil | Bridge `shellReady` → `DropVeil` |

深读：[[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]] · `docs/H5壳启动闪屏规范.md`

---

## 修复（编组 A 一次 commit）

1. 按阶段 1 **生成 AppIcon + Launch 两张真图**（深浅兼容 Launch，**仅 Native**）+ 同步 Native D/L token
2. 必要时：`./run.sh h5-post <工作区> --fix --sync-dev-url`（仅补登记/StoreKit；**勿**用其 PLACEHOLDER 覆盖真图）
3. OC/Swift：`sync_oc_host_launch_ui` / 模板 HostController（`ApplyLaunchTheme`）
4. H5：确认 `SplashView.vue` 双 rAF + `shellReady`
5. **Dark + Light 各冷启动一次**；断网验 Retry 两主题可读
6. **跑编组 H** 确认 AppIcon/Launch ≤300KB

## 提交信息（整组一条）

```
fix(boot): 启动品牌闪屏一体 — AppIcon + Launch 真图 + 深浅主题 + shellReady

- AppIcon 1024 + Launch 1125×2436 **均按视觉锁生成真图**（Native 单份，深浅均可读，非 PLACEHOLDER/厂包）
- 删除 `h5/assets/{prefix}_launch/`；`launchPlaceholderAsset` = `native:...`
- Native Veil/Retry 跟 LAUNCH_D/L token；Light/Dark 冷启动 + Retry 已验
- shellReady 撤 Veil；禁 setTimeout(boot) 与通用抄版 Loading/Retry
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 后续：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组H-图片体积/SKILL|编组 H 图片体积]]（编组 A 真图后必跑）
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
