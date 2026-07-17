# h5-shell-pipeline 壳配图与 AppIcon Agent 生成（pitfalls · 2026-07-13）

> 跨包共性：新仓 H5 壳资源分工 · 勿误判为缺 logo 拷贝 bug。

## 壳 raster 占位（retry_illustration）

| 项 | 说明 |
|----|------|
| **登记** | `本包资源布局.json` → `assetSlots[].slot = retry_illustration` |
| **路径** | `{混淆 assetRoot}/{prefix}_panel_retry_offline.png`（如 `bundled_vault_bn/qebut_panel_retry_offline.png`） |
| **流水线** | `lock.dimensions` 写 PLACEHOLDER + `image_prompts.md/json` |
| **成品** | Agent 按 manifest 覆盖同路径 PNG |
| **用途** | WebView 加载失败 / 离线重试面板插图（非 App Icon） |

相关：[[h5-shell-retry-slot-与-render-拆分-pitfalls-20260707]]

## App Icon / Logo

| 误区 | 事实 |
|------|------|
| 新仓应拷贝 `default-app-icon.png` | **否** — 设计为 Agent 产包后生成 |
| Swift 模板缺 `AppIcon.png` 是 bug | **否** — 模板只留 `Contents.json`，故意空槽 |
| `xcode_delivery.apply_default_app_icon` 负责 H5 Swift | **否** — 仅 Flutter `dev.pubget/analyze` 路径；且新仓无源文件 |

### 按包类型

| pack_type | AppIcon 来源 |
|-----------|--------------|
| `h5_swift_shell` | Agent → `AppIcon.appiconset/AppIcon.png`（1024×1024） |
| `h5_oc_shell` | 模板自带 `AppIcon-1024.png`；可 Agent 替换 |
| `h5_shell` / `h5_flutter_shell` | Agent + `image_prompts`；`xcode_delivery` 拷贝为遗留（新仓缺源则跳过） |

### 自检

- [ ] `lock.dimensions` 后 retry 占位存在且 `image_prompts` 有条目
- [ ] `build.agent` 或 `generate-assets` 后 `AppIcon.png` 已写入且非 PLACEHOLDER 水印
- [ ] 勿为 Swift 壳补 `default-app-icon.png` 拷贝逻辑当作主路径

## Launch 占位（Native 单份 · 20260713）

| 误区 | 事实 |
|------|------|
| Launch 须 Native + H5 `assets/{prefix}_launch/` 三端同 hash | **否** — 冷启动只读 App 包内 imageset；H5 副本为历史冗余 |
| `launchPlaceholderAsset` 写 `assets/..._launch/...` | **否** — canonical：`native:Assets.xcassets/launch_placeholder.imageset/launch_placeholder.png` |
| `image_compress` 缩放 Launch 像素以减体积 | **否** — Launch **1125×2436** dimension-locked；仅 pngquant 等保尺寸压图 |
| 仅锁 `AppIcon-1024.png` 文件名 | **否** — xcodegen 常用 `AppIcon.png`；`LaunchPlaceholder.imageset` 大小写须匹配 |

### image_compress 锁尺寸（20260717）

| 项 | 说明 |
|----|------|
| **现象** | 编组 H 后 AppIcon/Launch 像素变小（如 1024→628、1125×2436→812×1760），Veil/LaunchScreen 糊或裁切 |
| **根因** | `is_dimension_locked_asset` 只认 `AppIcon-1024.png` + 小写 `launch_placeholder.imageset` |
| **修复** | 增锁 `AppIcon.png` + `LaunchPlaceholder.imageset`；超 300KB 用 **pngquant 保尺寸**，禁 Pillow/sips 缩放 |
| **案例** | Yeario · Peopio TEST-0717 [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Yeario-Peopio-编组AHB-20260717]] |

### 自检

- [ ] Native `launch_placeholder.imageset/launch_placeholder.png` 存在且 1125×2436
- [ ] imageset 标注 **`@3x`**（勿把 1125×2436 标成 `1x`）
- [ ] Launch Veil 与 `UILaunchScreen` **同缩放**（推荐 `scaleAspectFit` + 满幅构图 PNG）
- [ ] PNG 内 Logo 占画布足够高度（勿仅上下留空却指望 fill 放大）
- [ ] `test ! -f h5/assets/{prefix}_launch/launch_placeholder.png`
- [ ] 登记 URI 以 `native:` 开头
- [ ] `h5_shell_placeholders` Gate 无 legacy H5 launch 告警

会话：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Launch-Native单份真源-20260713]] · Meowio Launch 缩放：[[1_项目/h5-shell-pipeline/_sessions/Meowio/h5-shell-pipeline-Meowio-H5商店Native启动资源-20260717]]

### retry_illustration · boot-brand 同步（Swift 壳）

| 项 | 说明 |
|----|------|
| **登记路径** | `assets/kr_raster_vault_mv/{prefix}_panel_retry_offline.png` |
| **Bundle 真源** | `ios/{App}/assets/kr_raster_vault_mv/`（`project.yml` resources） |
| **易错** | 根目录 `assets/` 副本仍是 PLACEHOLDER；`KtvBundleMediaMk` 未搜 `kr_raster_vault_mv`；Swift 错误态未 `UIImage` 加载 |
| **boot-brand** | Agent 暂存 `design_assets/boot-brand/`，须手动 cp 至上述 canonical 路径后 Clean Build |

## 氛围壁纸（Ambient raster · Native 单份 · 20260715）

| 项 | 说明 |
|----|------|
| **现象** | CDN H5 已更新但真机背景空白；或删 `.source.jpg` 后 Xcode 报 `No such file or directory` |
| **根因** | 大图仅应随 **Native 安装包** 分发，CDN 包故意不含；旧壳未 rebuild；手动删资源后 **pbxproj 仍引用旧文件名** |
| **修复** | `assets/{混淆 raster 目录}/ambient-wallpaper.jpg` 纳入 `project.yml` → **`xcodegen generate`**；H5 用 Bridge **`fetch`/`readFile` → blob/data URL**，禁 CSS `url({assetScheme}://…)` 作背景 |
| **体积** | 1125×2436 JPEG **< 300KB**；勿保留 `.source.jpg` 进 Copy Bundle Resources |
| **CDN** | `copy-to-h5-site` / `h5_site` **不上传** wallpaper 目录 |

### 自检

- [ ] Native 目录有且仅有一张 runtime JPEG（无 `.source` 副本进 bundle）
- [ ] pbxproj 无已删文件名引用（改资源后跑 xcodegen）
- [ ] H5 `ambientWallpaper`（或等价）在 `shellReady` 后带重试加载
- [ ] 真机 CDN 入口：须 **重装含新资源的 iOS 包**，非仅更 H5

### 案例

- Temioo：Launch Native 单份（[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Launch-Native单份真源-20260713]]）
- Dawnii：氛围壁纸 Native + Bridge（[[1_项目/h5-shell-pipeline/_sessions/Dawnii/h5-shell-pipeline-Dawnii-Native氛围壁纸与CDN-20260715]]）

## 案例

- Buildioo TEST-0714：[[1_项目/h5-shell-pipeline/_sessions/Buildioo/h5-shell-pipeline-Buildioo-壳资源与AppIcon-20260713]]
- Peopio TEST-0717 Agent 全链路：[[1_项目/h5-shell-pipeline/_sessions/Peopio/h5-shell-pipeline-Peopio-Agent生图与Native配图-20260717]]
- Yeario TEST-0717 Agent 全链路：[[1_项目/h5-shell-pipeline/_sessions/Yeario/h5-shell-pipeline-Yeario-Agent壳配图与Native壁纸Seed-20260717]]

## 生图路径选择（Agent vs 脚本 · 20260717）

| 误区 | 事实 |
|------|------|
| 占位替换默认用 Pillow 程序化绘制即可 | 用户若要求 **Agent 生图**，须用 Cursor `GenerateImage`（或 design skill Gemini），**勿**用 `render_*_assets.py` 渐变/几何代替 |
| Agent 母版可直接 pngquant 到 Canonical 无备份 | 批量压图可能覆盖 AppIcon 为错误衍生图；**保留** `design_assets/boot-brand/` 与 `.cursor/.../assets/*-agent.png`，Canonical 仅从母版 `sips`+压图 |
| 氛围壁纸必须是 PNG | 1125×2436 **JPEG <300KB** 可接受（Peopio/Meowio 实践）；登记路径与 `ambientWallpaper.ts` mime 须一致 |

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
