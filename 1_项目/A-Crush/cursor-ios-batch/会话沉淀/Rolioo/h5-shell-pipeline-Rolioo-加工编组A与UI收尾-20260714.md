# Rolioo · 加工编组 A + UI 收尾（2026-07-14）

> 工作区：`h5-shell-pipeline/output/Rolioo-Swift/Rolioo`  
> 批次：B0714-03 · `h5_swift_shell` · IAP 前缀 `Dice00`  
> 范围：**仅 Rolioo**，不涉及 Teavoo / 其他包

## 会话结论

本会话完成 Rolioo 产包后加工的 **编组 A（启动品牌闪屏一体）** 与多项 H5/UI 收尾；编组 **C（IAP 壳侧）**、**E（H5 去风味）** 在此前已验收通过。

| 主题 | 结论 | 关键路径 |
|------|------|----------|
| **编组 A** | ✅ 核心项已过 | AppIcon 1024 + Launch 1125×2436 真图；Splash 同构；shellReady；D/L 主题 |
| AccentColor / LaunchBackground | ✅ | 对齐 `--dnmrl-primary` / `--dnmrl-bg` |
| 全站 emoji → SVG | ✅ | `GameIcon` + `index.html` symbol 扩展 |
| Bridge Plaza 无法滚动 | ✅ | 补 `page-shell subpage-shell` |
| Welcome 引导 | ✅ | 4 步 + 协议门；Back 置底；无 emoji |
| Board Setup 美化 | ✅ | 游戏风卡片 / 滑条 / segment |

## 编组 A 详情

### 检测前问题

- AppIcon、Launch 均为 **PLACEHOLDER** 水印图（尺寸正确但不可提审）
- `SplashView` 纯文字，与 Launch 图不同构
- `LaunchBackground` 仅 light；`AccentColor` 厂包天蓝 `#0EA5E9`
- Native Retry 通用蓝 UI；`BwLaunchStyleIy` 无 D/L token

### 修复产出

| 资产 | 路径 | 说明 |
|------|------|------|
| AppIcon | `ios/Rolioo/Assets.xcassets/AppIcon.appiconset/AppIcon.png` | 1024×1024 骰子走格 motif 真图 |
| Launch | `ios/Rolioo/Assets.xcassets/LaunchPlaceholder.imageset/launch_placeholder.png` | 1125×2436 cover crop |
| 母版备份 | `design_assets/boot-v2/` | 同上 |
| H5 Splash | `h5/src/views/SplashView.vue` | 透明底 + board 卡 + loader + 双 rAF `shellReady` |
| LaunchStyle | `fjnd_app_entry_mv.swift` + `gxt_web_view_controller_pe.swift` | D/L token · Veil α · `applyLaunchTheme` · Retry 品牌橙 |
| LaunchBackground | `LaunchBackground.colorset` | light `#FFFBF7` / dark `#120E0C` |
| AccentColor | `AccentColor.colorset` | light `#EA580C` / dark `#FB923C` |

### 复测（编组 A）

- ✅ 尺寸 / 无 PLACEHOLDER / `native:` 登记 URI / 无 `h5/assets/dnmrl_launch/`
- ✅ `scaleAspectFill` · shellReady Bridge · 4s fallback
- ⏳ 编组 H：AppIcon ~356KB、Launch ~502KB，待保尺寸压图
- ⏳ 模拟器 Dark/Light 冷启动 + 断网 Retry 人工各 1 次

### h5-post 误报

`Native 壳未处理 shellReady` — 混淆文件名未命中 `h5_post_delivery.py` 扫描规则；实际 `nryp_web_bridge_handler_or.swift` 已实现。

## emoji → GameIcon

**动机**：设计系统禁止 emoji 作结构图标；BoardLive / Plaza / challengeAudience 等仍残留 emoji。

| 文件 | 变更 |
|------|------|
| `h5/index.html` | 新增 shield、trophy、gesture、RPS、audience 等 25+ symbol |
| `challengeAudience.ts` | `icon` 字段改为 symbol 名 |
| `promptBank.ts` | `CATEGORY_LABEL` 去 emoji；新增 `CATEGORY_ICON` |
| `BoardLiveView.vue` | 挑战 UI / snack 去 emoji |
| `BoardDetailView.vue` | 护盾 `GameIcon` |
| `ChallengeMomentCapture.vue` | camera / mic / record |

`h5/src` 扫描已无 emoji 字符。

## Bridge Plaza 滚动

**现象**：Bridge capability matrix 列表截断，无法滚至 IAP / Raw response。

**根因**：`PlazaView` 外层仅 `c-dnmrl-plaza`，缺 `page-shell subpage-shell`；全局 `html/body/#app` 均为 `overflow: hidden`。

**修复**：

```html
<div class="page-shell subpage-shell c-dnmrl-plaza">
```

内层去掉多余 `page-stack`。同步 `h5/pages/plaza.vue.tpl`。

**关联 pitfall**：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]

## 编组 C / E（本会话前已通过，备查）

- **C**：无 `.storekit`；`#/store` SKU `Dice00`–`Dice18`；Plaza 测购 `311400`；取消购买静默关 loader
- **E**：`collect_h5_deflavor_violations` OK；Native `RoliooWebViewDeflavor.install()` + scroll indicator 关

## 待续（未在本会话完成）

- 编组 H 图片体积
- Info.plist `NSAllowsLocalNetworking`（本地 Vite，非编组 A）
- 模拟器编组 A 深浅冷启动验收
- 其余编组 B/D/F/G/I/J/K 按 [[H5壳加工索引模版]] 逐项勾选

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Rolioo]]
- 编组 A 规范：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
- 案例参考：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Teavoo/h5-shell-pipeline-Teavoo-编组A-启动品牌-v2-20260714]]
- 顶栏滚动：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
- 图标：[[2_领域/cursor-ios-batch-流水线/h5-icon-sprite与uupm-brief桥接-pitfalls-20260713]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
