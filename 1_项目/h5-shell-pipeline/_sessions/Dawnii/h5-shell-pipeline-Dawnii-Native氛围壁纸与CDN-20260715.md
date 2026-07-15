# h5-shell-pipeline — Dawnii Native 氛围壁纸与 CDN 部署（2026-07-15）

## 背景

Dawnii（`h5_swift_shell` · TEST-0714）需将全屏氛围背景图打入 **Native 安装包**，H5 经 Bridge 读取；CDN 部署包不含壁纸。顺带清理 >300KB 冗余图、启动占位改 JPEG、WebView 切 CDN 入口。

## 目标

| 项 | 要求 |
|----|------|
| 壁纸体积 | 单张 **< 300KB** |
| 分发 | 仅 Native `assets/mhq_raster_vault_vf/dawnii-ambient-wallpaper.jpg` |
| H5 加载 | Bridge `fetch(dawnii-asset://…)` / `readFile` → blob 或 data URL |
| CDN | `copy-to-h5-site.mjs` **不上传** `wallpaper/` |
| WebView | `useBundledH5 = false` → `https://test.darin.beauty/dawnii/` |

## 现象

1. 本地 Vite 有背景，CDN 部署后背景空白
2. 删除 `dawnii-ambient-wallpaper.source.jpg` 后 Xcode Run 报 `No such file or directory`
3. CSS `url(dawnii-asset://…)` 在 WKWebView 中不可靠

## 根因

| 现象 | 根因 |
|------|------|
| CDN 无背景 | 壁纸故意不进 H5 包；旧 iOS 安装包未含 `mhq_raster_vault_vf/` |
| `.source.jpg` 报错 | `project.pbxproj` 仍引用已删文件，未重跑 xcodegen |
| CSS scheme 失效 | WKWebView 对 CSS 背景中的 custom scheme 子资源支持差（同 seed 配图蓝问号类问题） |

## 修复方案

### Native 资源

- 路径：`ios/Dawnii/assets/mhq_raster_vault_vf/dawnii-ambient-wallpaper.jpg`（1125×2436 · ~244KB）
- `project.yml` 纳入 `mhq_raster_vault_vf` 目录
- 删 `.source.jpg` 备份后执行 **`xcodegen generate`** 刷新 pbxproj

### H5 加载（`ambientWallpaper.ts`）

1. `fetch(elyoassetScheme + path)` → blob URL
2. 失败则 `readFile` → base64 data URL
3. 重试 0 / 120 / 400 / 1200ms；`App.vue` + `SplashView` 在 `shellReady` 后触发
4. 同时写 CSS 变量 `--pwdjq-ambient-wallpaper-url` 与 `<img class="u-pwdjq-ambient__wallpaper-img">`

### 脚本

| 脚本 | 作用 |
|------|------|
| `render_ambient_wallpaper.py` | 原地重压缩 `dawnii-ambient-wallpaper.jpg`，无 source 依赖 |
| `render_launch_placeholder.py` | 从壁纸裁切生成 launch JPEG |
| `copy-to-h5-site.mjs` | 部署注释说明壁纸在 Native |

### WebView 配置

```swift
// sexi_shell_config_py.swift
static let useBundledH5 = false
static let bgbh5EntryUrlEl = "https://test.darin.beauty/dawnii/"
```

`tp_web_content_resolver_pi.swift`：bundled 模式增加 `h5_site/dawnii/index.html` 等多路径候选。

## 清理项

- 删除 `h5/public/wallpaper/` 大体积 AI/seed 图（~2.7MB 级）
- Launch：`launch_placeholder.png` → `launch_placeholder.jpg`（~282KB）

## Git 提交（6 次 · Dawnii-Swift）

| 提交 | 说明 |
|------|------|
| `0698797` | feat(native): 将氛围壁纸打入安装包资源 |
| `c8186df` | feat(h5): 通过 Bridge 加载 Native 氛围壁纸 |
| `6efba81` | chore(h5): 壁纸/启动图脚本与 CDN 部署调整 |
| `d99429b` | fix(native): 启动占位图改为 JPEG 并压缩 |
| `bd41a80` | chore(native): WebView 切 CDN 并完善 bundle H5 入口解析 |
| `23fc1ee` | chore(h5): 同步法律文档 bundled 时间戳 |

## 验收清单

- [ ] 重装含新 Native 资源的 iOS 包
- [ ] 上传 `h5_site/dawnii/` 至 CDN
- [ ] Plaza / Bridge：`readFile('assets/mhq_raster_vault_vf/dawnii-ambient-wallpaper.jpg')` 非 `FILE_NOT_FOUND`
- [ ] 真机 CDN 入口 Splash/Hub 可见氛围壁纸
- [ ] `xcodegen generate` 后 pbxproj 无 `.source.jpg` 引用

## 关联规范

- Launch Native 单份真源：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Launch-Native单份真源-20260713]]
- Seed 配图 readFile 预览：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组I-默认首发数据/SKILL]]
- 壳 raster 占位与 Native 大图：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]]

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Dawnii]]
