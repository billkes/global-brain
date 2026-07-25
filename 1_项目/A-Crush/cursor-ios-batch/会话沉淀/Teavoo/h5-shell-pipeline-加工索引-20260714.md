# Teavoo H5 壳加工索引（20260714）

> 工作区：`h5-shell-pipeline/output/Teavoo-Swift/Teavoo/`  
> pack_type：`h5_swift_shell`  
> **阶段**：产包后加工 · **按编组同批，禁止拆散** · **20260714 归档**

## 编组加工结果（2026-07-14）

| 编组 | 结论 | 备注 |
|------|------|------|
| **A 启动品牌闪屏** | ✅ v2 | **游戏风三件同构**（Icon + Launch + Splash）；深浅主题；见 [[h5-shell-pipeline-Teavoo-编组A-启动品牌-v2-20260714]] |
| B H5 入口部署 | ✅ | `h5EntryUrl` `http://192.168.11.74:5174/` · ATS · `--sync-dev-url` |
| C IAP 壳侧 | ✅ | 无 StoreKit；Plaza 测购 `311400`；catalog `Paint00`–`Paint18` |
| D H5 首屏合规 | ✅ | Legal bundled + Welcome 像素画文案；无 demo CTA |
| I 默认首发数据 | ✅ | `defaultSeed.ts` 4 packs；`ensureBootstrapData`；`resolvePhotoDisplayUrl` |
| E H5 去风味 | ✅ | deflavor gate 通过；`TeavooWebViewDeflavor` |
| F iOS 清单 | ✅ | ATS 局域网 · Associated Domains entitlements · PrivacyInfo |
| G 编译 | ✅ | xcodebuild 模拟器 BUILD SUCCEEDED |
| H 图片体积 | ⏳ | AppIcon ~217KB ✅；Launch ~559KB（1125×2436 保尺寸可略超 300KB） |

## 编组 A 资产记录（v2 · 2026-07-14）

| 资产 | 路径 | 说明 |
|------|------|------|
| AppIcon 1024×1024 | `ios/Teavoo/Assets.xcassets/AppIcon.appiconset/AppIcon.png` | pixel board 卡 + 三色像素 + 金星；深靛底 |
| Launch 启动图真图 | `ios/Teavoo/Assets.xcassets/LaunchPlaceholder.imageset/launch_placeholder.png` | 1125×2436；与 Icon 同 motif + Teavoo 字标 |
| 母版备份 | `design_assets/boot-v2/` | v2 出图 + crop 母版 |
| H5 Splash | `h5/src/views/SplashView.vue` | 透明 ambient + hero 卡同构 |
| LaunchBackground | `LaunchBackground.colorset` | light `#FFF7ED` / dark `#1E1B4B` |
| 登记 URI | `launchPlaceholderAsset` → `native:Assets.xcassets/launch_placeholder.imageset/launch_placeholder.png` | ✅ |
| 视觉锁 | `global.css` primary `#6d28d9` / accent `#f59e0b` / dark bg `#1e1b4b` / light bg `#fff7ed` | Fredoka + Nunito |

## 编组 B 部署产物

| 资产 | 路径 | 说明 |
|------|------|------|
| H5 monolith | `h5_site/teavoo/index.html` | `npm run build:deploy`；~152KB singlefile |
| 登记 | `bundleEntryPath` = `h5_site/teavoo/index.html` | 与 `本包登记信息.json` 一致 |

## 项目完结确认

| 项 | 状态 |
|----|------|
| 编组 A：LaunchScreen→Veil→shellReady 无黑屏 | ✅ |
| Vite 冷启动无 Load timeout | ✅（shellReady fallback + ATS · 20260714） |
| 深浅主题 Launch offline UI 正常 | ✅（`traitCollectionDidChange`） |
| Git 已推 / 本地完结 | 本地加工完成；未推 remote |

## 本仓提交链

| 编组 | commit | 说明 |
|------|--------|------|
| A | （待提交） | fix(boot): 启动品牌闪屏一体 |
| B–I | （待提交） | 同上批次或按编组拆分 |

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]]
- 编排：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Teavoo/h5-shell-pipeline-Teavoo-编组A-启动品牌-v2-20260714]]
- 离线 pitfall：[[2_领域/cursor-ios-batch-流水线/h5-shell-Vite冷启动offline-pitfalls-20260714]]
- 编组 A：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
