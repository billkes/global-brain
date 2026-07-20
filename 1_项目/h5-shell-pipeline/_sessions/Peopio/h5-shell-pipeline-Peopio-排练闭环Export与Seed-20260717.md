# Peopio · 排练闭环 · Export Slides · Seed v3

> 2026-07-17 会话沉淀 · `/hukess-end` 于 2026-07-20  
> 包路径：`output/Peopio-Swift/Peopio`

## 本轮结论

围绕 **Runs / Live / Export / Seed** 把「联系人绑定排练 → Live 对照幻灯片 → 导出卡带 slides → 默认数据可演示三课程」打通；并修复导出页看不到 slides 的壳检测误判。

## 已落地

### Live
- 彩排页读取 `draft.slidePaths`，`resolvePhotoDisplayUrl` 水合后展示 Reference 轨（切换 / 缩略图 / 全屏）
- 保存 run 时拷贝 `slidePaths` 到 `RehearsalRun`

### Run Detail / Export
- Run Detail **去图**：仅文案指标 +「N reference slides · shown on export card」
- Export 节奏卡 Canvas：Notes 后最多 8 张，**一行 4、最多 2 行、1:1 cover**；画布高度随内容撑开
- 预览区 `height: auto`，不限高

### Runs Tab
- 课程 Chip **固定** All / Work / Social / Family（不再按数据隐匿）
- `+` → `NewRehearsalSheet`：选 Course + Contact（有联系人时必选）→ 草稿写 `profileId`
- 排序/日期工具条上间距 + 下方小字 hint
- Your Drafts：**长按删除**，`removeDraft` 级联删 `draftId` 关联 Sessions
- Circle Tab 图标：`home` → `orbit`（圆环枢纽）

### 产品文档 / Seed
- 更新 `Peopio - Glance & Note.md`（Tab 名、新建流、长按删、导出 slides、演示路线）
- Seed → `beydd_bootstrap_v3`：3 人 × Work/Social/Family；3 ready 草稿 + 3 Sessions；Work 导出 4 张 slides
- 种子图 3→5：`seed_avatar_jordan_01.jpg`、`seed_slide_02.jpg`（Agent GenerateImage → sips → `af_seed_bundle_ja/`）；Swift `ensureSeedAssets` 文件名列表同步

## 踩坑（已提纯）

**导出卡无 slides，但 Run Detail 显示有 N 张**

| 项 | 说明 |
|----|------|
| 现象 | Detail 计数来自 `getRunSlidePaths`；Export Canvas 无图 |
| 根因 | `vaultAsset.isNativeShell()` 仍检 `__teavooNative` / `beydd`，壳为 `__peopioNative` / `peopioBridge` → 不走 `readFile` data URL，只回 `peopio-asset://`；`<img>` 可显，Canvas 画不上 |
| 修复 | `isNativeShell` 对齐 `__{slug}Native` + `{slug}Bridge`；Canvas 仅用可显示 URL（`data:` 等） |
| 提纯 | 追加 [[2_领域/cursor-ios-batch-流水线/h5-swift-bridge协议与广场页对齐-pitfalls-20260716]] #6 |

## 关键文件（相对包根）

- `h5/src/views/LiveView.vue` · `RunDetailView.vue` · `ExportView.vue` · `RunsView.vue` · `RunsView.logic.ts`
- `h5/src/components/NewRehearsalSheet.vue` · `TabBar.vue`
- `h5/src/lib/exportCard.ts` · `vaultAsset.ts` · `draftFlow.ts`
- `h5/src/store/data.ts` · `defaultSeed.ts` · `keys.ts`
- `h5/index.html`（`beydd-mark-orbit`）
- `ios/.../dbn_seed_assets_ld.swift` · `af_seed_bundle_ja/*`
- `Peopio - Glance & Note.md` · `image_prompts.md` / `.json`

## 验收备忘

- 清空本地后重开 → seed v3（三课程均有 Session；Work Export 满一行 4 图）
- Live 有 slides → Reference 轨；Export 预览卡内可见网格
- Runs `+` 必选课程/联系人；长按草稿确认后 Sessions 同步消失

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
