# Dawnii — 功能补齐 · UI 修复 · Seed 配图与 Xcode 工程

> 包：`output/Dawnii-Swift/Dawnii` · `h5_swift_shell` · batch TEST-0714 · 2026-07-15

## 摘要

本会话完成 Dawnii 五项 Bridge/业务缺口、Hub/Replay/Plaza 交互修复、编组 I 配图合规清理，并定位 **Seed 图 App 内不可见** 的根因：`dzvv_seed_bundle_sy` 磁盘有 JPG 但 **未跑 xcodegen → pbxproj 仅 .gitkeep → Copy Bundle Resources 无图**。

## 功能与 Bridge

| 项 | 落点 | 要点 |
|----|------|------|
| 导出扣费 + PNG | `ExportView.vue` | `canExportPublish` / `deductExportCost` / canvas PNG + `saveImage` |
| 语音复盘 | `VoiceRecapBar.vue` + `DetailView.vue` | 录音条集成 |
| Plaza Bridge QA | `PlazaView.vue` + `PlazaView.logic.ts` | 能力矩阵；`takePhoto` / `getProducts` 等 |
| 挑战包 IAP | `ChallengePacksView.vue` `#/packs` | 真 StoreKit |
| saveImage 3303 | `aw_web_bridge_handler_pb.swift` | `PHAssetCreationRequest` + `photosAdd` 权限 |
| Hub 拍照 | `HubView.vue` + `pickImage.ts` | `camera`→`takePhoto`；`MediaSourceSheet` |
| launch_placeholder | `Assets.xcassets/...` | 进度条约 62%，非拉满 |

## UI / 交互

| 问题 | 修复 |
|------|------|
| Hub `+8 folded` 不可点 | `hub-cube.css`：`timeline-scroll` `pointer-events:none`，卡片 `auto` |
| Replay 日历不显示 | `ReplayView.vue`：日历常显；周筛选与 chip 联动 |
| Replay filter tab 异常 | 去 `pick-row`；`inline-flex` chip |
| Plaza 无法滚动 | 外层改 `scroll-tab-page`（同 Export/Detail） |

## 配图与编组 I 合规

| 路径 | 处置 |
|------|------|
| `ios/Dawnii/dzvv_seed_bundle_sy/` | **真源**：4× seed JPG + `seed_recap_demo.wav` |
| `h5/public/assets/img` 软链 | **已删**（Swift 壳走 `photos/seed/` + `readFile`） |
| `assets/mhq_raster_vault_vf/pwdjq_panel_retry_offline.png` | **已删**占位图；离线重试改 SF Symbol |
| SeedBundle 内误拷 retry png | **已删**；`render_seed_assets.py` 不再复制 |

**Git 状态（会话末）**：4 张 JPG **未 commit**，仅 `.gitkeep` 在版本库 → 换机/CI 会丢图。

## Seed 数据与看图路径（产品行为）

- **Clear all data**（`clearAllData`）清空 localStorage + bootstrap 标记；**编组 I：不自动再灌**。
- 恢复 demo：**Welcome → Continue**（`ensureBootstrapData`）或卸载重装后走 Welcome。
- **列表不显示 seed 大图**：仅相机图标 / 条数。
- **看图路径**：**Replay → 点某天卡片 → Replay Detail** → 时间轴条目下 `EvidenceThumb`（detail 变体）。
- 带 seed 图的 demo 日（相对设备「今天」）：昨天（如 Jul 14）Morning run / B-roll shoot；今天 Edit reel draft 等。

## 根因：Xcode 里看不到 / App 无图

```
磁盘 dzvv_seed_bundle_sy/*.jpg 存在
    ↓ 未 xcodegen
project.pbxproj 仅注册 .gitkeep
    ↓
Copy Bundle Resources 无 JPG
    ↓
ensureCopied() 读 bundle 失败（静默 continue）
    ↓
清数据/重装后 App 内无图
```

**Fix**：`project.yml` 已有 `resources: ios/Dawnii/dzvv_seed_bundle_sy` → 在包根执行 **`xcodegen generate`** → Clean Build → Run → Welcome Continue。

## 验证清单

- [ ] Xcode `dzvv_seed_bundle_sy` 见 4 JPG + wav，Build Phases → Copy Bundle Resources 含它们
- [ ] 模拟器：Welcome Continue 后 Replay 有多天卡片
- [ ] Replay → Jul 14（昨天）→ Detail 见大图
- [ ] Hub 右上角 → Take Photo / Library
- [ ] Plaza 可滚到底
- [ ] `npm run build:deploy` 后 H5 与壳一致

## 关键文件

- `h5/src/views/ReplayView.vue` · `HubView.vue` · `PlazaView.vue`
- `h5/src/lib/vaultAsset.ts` · `pickImage.ts`
- `h5/src/store/defaultSeed.ts`
- `ios/.../dzvv_seed_bundle_sy/`
- `ios/.../cc_seed_assets_en.swift` · `aw_web_bridge_handler_pb.swift`
- `project.yml` · `Dawnii.xcodeproj/project.pbxproj`

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Dawnii]]
- 编组 I：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组I-默认首发数据/SKILL]]
- 编组 H：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组H-图片体积/SKILL]]
- bootstrap gate：[[2_领域/cursor-ios-batch-流水线/h5-default-seed-bootstrap未挂载-pitfalls-20260713]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
