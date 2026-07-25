# Flutter 图片资源对齐踩坑

> 通用流程见 `2_领域/App-Store-审核风控/a面研发checklist/03-Flutter图片资源对齐/SKILL.md`  
> 案例：Treloo（87-0701）`1_项目/A-Crush/cursor-ios-batch/合包索引/Treloo-20260630-A面修复索引.md` §7 · Petloo（87-0701）`1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-A面索引.md` §Assets · **Braoio（87-0701）** `1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-A面索引.md` §Assets · **Inkloo（87-0702）** `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md` §Assets lib-first 对齐

---

## 两套 manifest，以 lib 为准

| 来源 | 写入时机 | 典型内容 |
|------|----------|----------|
| `image_prompts.json` | Phase 3 + Phase 9/10 Agent | 业务真图（grain、splash、chip、pack cover 等） |
| `本包资源布局.json` → `assetSlots` | Phase 3 脚手架 | tab_scene、welcome_hero、empty_state 等 **布局 slot 占位** |

实现迭代后，**代码实际引用**可能与 `assetSlots` 脱节（Welcome 改字母 monogram、空态改文案、grain 改路径别名）。对齐时：

1. 以 `lib/` 中 `Image.asset` / `VntarImageBox` / `VnAssetPaths*` **+ JSON seed** 为准；
2. 不在 `image_prompts`、不在代码、不在 seed JSON 的 PNG → **可删**；
3. `本包资源布局.json` 与 `本包维度锁.json` 的 `assetSlots` 同步清空或改指向实际路径。

---

## JSON seed 间接引用（audit 误报 UNUSED）

`audit_assets.py` 只扫 `lib/`、`test/` 的 Dart 字符串，**不扫** `assets/**/*.json`。

典型：`vn_reference_seed_pu_ar.json` 内 `coverAsset` / `thumbnailAsset` → 运行时经 Entity 解析 → `VntarImageBox.asset(vnPackAr.vnCoverAssetAr)`。

**Agent 必做**：rg `assets/` 下 JSON 的 `*Asset` 字段，并入引用集后再删「UNUSED」。  
Treloo 曾误报 6 个 pack/chip 为 UNUSED，实际均被 seed 引用。

---

## 孤儿常量 + 占位 PNG

| 信号 | 处理 |
|------|------|
| `VnAssetPaths*` 有 `static const`，但 UI 用 `Icon` / `Text` | 删常量 + 删对应 PNG（若存在） |
| `资源说明.md` 列占位路径，但 `image_prompts.json` 无 entry | 多为 Phase3 slot，优先查 lib 是否引用 |

---

## phase9 gate 范围有限

`phase9_asset_gate_passes` **仅校验** `image_prompts.json` 中 `skipped: false` 的路径（存在且 ≥5120B）。

**不能**推断：磁盘无多余占位、layout slot 已替换、`audit_assets.py` exit 0。

完整验收（SKILL §C）还须：Agent 目视、PLACEHOLDER=0（含 layout slot）、manifest 文案与磁盘一致。

---

## Treloo 87-0701 对照

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 17 | 11（= manifest live） |
| layout slot 占位 | 6（条纹 PLACEHOLDER 图） | 已删 |
| 孤儿常量 | `vnWelcomeHeroAr` | 已删 |
| `audit_placeholders.py` | exit 0 | exit 0 |
| `phase9_asset_gate` | True | True |
| `audit_assets.py` | exit 1（seed 误报） | exit 1（预期，seed 仍不扫） |

保留的 11 张：grain、scrim、doodle、export_frame、chip×3、pack×4；Welcome / 空态 / Tab scene 无 raster 依赖。

---

## Petloo 87-0701 对照

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 13 | **8**（= manifest live = `TeqpeAssetPathsqe`） |
| uniform PLACEHOLDER | **10 张同 MD5**（代码路径 `teqpe_*`） | **0**（Agent GenerateImage ×8） |
| manifest live | tab_scene×3 + root_grain（lib 未引用） | **8 条 teqpe_* + empty_mark** |
| layout slot 占位 | 5（含 welcome_hero） | 已删 |
| 孤儿常量 | `rootGrainqe` | 已删 |
| `audit_assets.py` | exit 1（5 UNUSED） | **exit 0** |
| `phase9_asset_gate` | True（**未覆盖代码路径占位**） | True |

**Petloo 特有风险**：Phase10 通过时，manifest 验的是 layout slot，**运行时 8 张 `teqpe_*` 仍可全是 uniform 条纹 PLACEHOLDER**（10 同 MD5）。须按 `TeqpeAssetPathsqe` 重写 manifest 并 Agent 补图。索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-A面索引.md` §Assets。

---

## Braoio 87-0701 对照

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 26 | **22**（= manifest live = 完整引用集） |
| 条纹 PLACEHOLDER | **4**（3 tab_scene + **运行时 root_grain**） | **0** |
| Phase10 程序化图 | 18 张（渐变+框线，非烹饪主题） | **22 张 Agent GenerateImage** |
| manifest live | 4（Phase3 slot） | **22**（`AppEpyConstants` + `bepy_tutorial_epy_manifest.json`） |
| layout slot 未引用 | 3 tab_scene + `grain_epy_shell_film` | 已删 |
| `audit_placeholders.py` | exit 0（仅 4 条 manifest） | exit 0（22 条） |
| 完整引用集（lib+常量+JSON） | 22 ref / 26 disk | **22 / 22** |
| `audit_assets.py` | exit 1（JSON seed 误报） | exit 1（预期，seed 仍不扫） |

**Braoio 特有风险（Petloo 变体 + Phase10 双层占位）**：

1. **manifest 只验 slot，运行时另有 18 张**：Phase10 `render_image_prompts_local.py` 程序化写入 boot/blob/cards/glyphs（≥5120B、MD5 各异），但 **仍是通用渐变占位风**；manifest 4 条 slot 仍是条纹 PLACEHOLDER。
2. **grain 路径别名**：视觉锁写 `grain_epy_shell_film`，代码 `AppEpyConstants.grainepyShellPath` → `root_epy_grain_layer_ch`；后者在 `ShellEpyBackground` **全局 6%  opacity 可见**，条纹 PLACEHOLDER 会漏到 UI。
3. **教程图 JSON 间接引用**：`assets/data/bepy_tutorial_epy_manifest.json` 内 `thumbPath` / `steps[]` → `ThumbnailEpyFrame` / `BepyImageBox`；`audit_assets.py` 不扫 JSON → 15 glyph 误报 UNUSED。

**保留 22 张**（7 surface + 15 glyph）：

- surface：`root_epy_grain_layer_ch` · `boot_epy_veil_tone` · `blob_epy_corner_moss` · `card_epy_*`×4  
- glyph：`thumb_epy_*`×6 · `step_epy_*`×9  

Tab scene×3 已删（Tab 用 Material Icon）；Welcome / 空态 icon font（skipped）。

**操作**：删 4 UNUSED → 从 `本包视觉锁.json` `assetBrief` 生成 22 条 manifest → Agent GenerateImage ×22 → `install_generated.py --force` → 清 `assetSlots` tab slot。

索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-A面索引.md` §Assets。

---

## Runioy 87-0701 对照（代码路径 ≠ manifest）

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| manifest live PNG | **6** | **6**（不变） |
| 磁盘 PNG | 6 | 6 |
| lib 引用路径 | **10**（含 4 条 phantom：`fapon_quell_splash_veil`、`fapon_export_card_*`、`fapon_velm_root_skin`） | **6**（= manifest = `FaponVelmAssetLane`） |
| 运行时报错 | Splash `Asset not found`；Welcome 黑区 + 标题对比度差 | 0 asset 断言 |
| phase9 gate | True（**未覆盖 phantom 路径**） | True |

**Runioy 特有风险（Braoio manifest 变体）**：

1. Phase3 Agent 在 `FaponVelmAssetLane` 写入 **语义化路径**（splash veil、export frame），但 Phase10 只落地 manifest 6 条。
2. Welcome hero **`welcome_ger_hero_plane_yy.png` 已在磁盘**，Welcome UI 未引用，中间 `Spacer()` 叠透明 Scaffold → 用户报「黑屏」。
3. 与 #09 叠加：Boot / Legal / Store / 16 处 push 子页均无 GlobalBackground。

**对齐操作**：phantom 常量改指向 live PNG 或删孤儿；`faponPageRoute` 包装路由；Welcome 加 hero 卡。详见 `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-黑屏修复.md`。

---

## Phase10 程序化 render ≠ Agent 真图（Braoio 类）

| 信号 | 说明 |
|------|------|
| phase9 / gate True | 只验 `image_prompts.json` live 路径存在且 ≥5120B |
| 磁盘 MD5 全不同 | Phase10 程序化 render 每张独立 hash，**仍可能是渐变/框线占位风** |
| manifest live 仅 slot | 运行时路径在 `AppEpyConstants` + tutorial JSON，**不在 manifest** |
| 目视 | 读 `root_grain` / thumb / step — 无烹饪图解即须 GenerateImage |

**Agent 必做**：以 lib 常量 + JSON seed + `本包视觉锁.assetBrief` 建完整引用集；manifest 重写覆盖全部 live 路径；勿因 phase9 True 或 MD5 无重复而跳过补图。

---

## Inkloo 87-0702 对照（Phase10 程序化 → lib-first Agent 对齐）

### Phase10 初态（程序化 render，gate True 但非真图）

| 指标 | 值 |
|------|-----|
| 磁盘 PNG | 13 |
| manifest | 13 entries（`assetBrief` 7 + `assetSlots` 6） |
| 来源 | `render_image_prompts_local.py` |
| phase9 gate | True（13/13 ≥5120B） |
| 目视 | 条纹/框线/渐变占位风（MD5 各异仍非主题真图） |

### 对话续跑 lib-first 对齐后

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 13 | **7**（= `UyAssetPathsPj` + `UyShellBackgroundPj`） |
| lib 引用 | 7 unique | **7**（不变） |
| manifest live | 13 | **7** |
| layout slot 占位 | 6（tab_scene×3 + glyph×2 + root_grain） | **0**（`assetSlots: []`） |
| 条纹/框线 PLACEHOLDER | tab_scene×3 + grain/header/sparkline 等 | **0**（Agent GenerateImage ×7） |
| `audit_assets.py` | 未跑 / 6 UNUSED | **exit 0** |
| phase9 gate | True（**未覆盖 lib≠manifest 脱节**） | True（7/7） |

**Inkloo 特有风险（Petloo slot 变体 + Phase10 假通过）**：

1. **manifest 13 条 ≠ lib 7 条**：Phase3 `assetSlots`（tab_scene、welcome_hero、empty_state、root_grain）写入磁盘 + manifest，实现改 **Icon 空态**（`FontAwesomeIcons.boxOpen`）、Welcome 仅 scrim、Tab 无 raster → 6 张孤儿 PNG。
2. **phase9 / `phase6_image_placeholder: 0` 不可信**：程序化 render 每张 MD5 不同、≥5120B，目视仍为三横条 tab_scene / 圆角框 sparkline。
3. **权威引用集**：`UyAssetPathsPj`（7 const）+ `uy_ui_helpers_pj.dart` 硬编码 grain/blob；**不以** `assetSlots` / 13 条 manifest 为准。

**保留 7 张**（全在 `uy_media_raster_pu_pj/`）：

- `uy_paper_grain_bf_pj` · `uy_corner_blob_ro_pj` · `uy_splash_skin_pu_pj` · `uy_welcome_scrim_bg_pj` · `uy_export_card_tm_pj` · `uy_sparkline_panel_bg_pj` · `uy_template_header_bg_pj`

**已删 6 张 UNUSED**：`root_grain_layer` · tab_scene×3 · `welcome_hero_plane` · `empty_state_mark`（glyph 桶已空，pubspec 根可保留）。

**操作**：删 6 UNUSED → `image_prompts.json` 缩至 7 条 → 清 `assetSlots` → Agent **GenerateImage ×7** 覆盖同路径 → `audit_assets.py` 验收。

索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md` §Assets lib-first 对齐。

---

## Skinoo 87-0701 对照（Phase10 占位 + slot 脱节 → Agent GenerateImage）

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 12 | **6**（= `IkbsyAssetIksLaneby`） |
| lib 引用 | 6 | **6** |
| layout slot 占位 | 6（tab_scene×3 + grain/hero/empty） | **0**（`assetSlots: []`） |
| live 图 | Phase10 三横条 grain + 通用渐变框 | **Agent GenerateImage ×6** |
| `audit_assets.py` | exit 1（6 UNUSED） | **exit 0** |
| `audit_placeholders.py` | exit 0（MD5 各异仍占位） | exit 0 |

**Skinoo 特有风险**：视觉锁已写 6 raster + Cupertino icon，但 manifest 仍 12 条 slot；Phase10 live 6 张目视仍为条纹/框线占位。grain 别名 `ikbsy_grain_iks_shell_kp` 非 slot `root_grain_layer_jh`。

索引：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-assets-align-20260703.md` · `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-assets-agent-gen-20260703.md`。

---

## Fanioo 87-0703 对照（程序化 render → 多色真图）

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 11 | **5**（= lib `RtfamAssetPaths`） |
| layout slot 占位 | tab_scene×3 + grain/hero/empty | **0**（`assetSlots: []`） |
| live 图 | Phase10 条纹/纯色 stub | **`render_rtfam_assets.py` 多色程序化** 或 Agent GenerateImage |
| `audit_assets.py` | exit 1（6 UNUSED） | **exit 0** |

索引：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-assets-render-20260703.md`。

---

## Paiooi 87-0704 对照（V3 lib-first 9→4）

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 9 | **4–5**（= `PiaiiAssetLane`） |
| layout slot 占位 | tab_scene/welcome/empty | **0** |
| `audit_assets.py` | exit 1 | **exit 0** |

索引：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Paiooi/cursor-ios-batch-Paiooi-assets-align-20260704.md` · `assets-verify-20260704.md`。

---

## Swaioo 87-0701 对照（runtime OK + manifest 假红 → GenerateImage）

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 14（`swuva_*`） | **14** |
| lib 引用 | 14 | **14** |
| manifest live | **20**（含 Phase3 slot×6） | **14** |
| layout slot 占位 | tab_scene×3 + grain/hero/empty | **0**（`assetSlots: []`） |
| 单张体积 | ~16–82 KB 本地 render | **439 KB–1.9 MB** GenerateImage |
| `audit_assets.py` | exit 0 | **exit 0** |
| `audit_placeholders.py` | exit 1（6 MISSING） | **exit 0** |
| AppIcon MD5 | 三变体相同 | **三变体分化** |

**特有风险**：Designer `assetBrief` 已 14 条且代码已引用，但 `image_prompts.json` 仍 live 20 条 → `audit_placeholders` 报 MISSING，易误判为缺图。Tab/空态按 deck **勿补 raster**。

索引：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Swaioo/cursor-ios-batch-Swaioo-assets-align-gen-20260706.md`。

---

## Ordiio 87-0701 对照（Swaioo 同型：runtime OK + manifest 假红）

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 8（`maora_*_ora`） | **8** |
| lib 引用 | 8（`MaoraAssetPaths`） | **8** |
| manifest live | **12**（含 Phase3 slot×4） | **8** |
| layout slot 占位 | tab_scene×3 + root_grain | **0**（`assetSlots` 改指向 `maora_*`） |
| `audit_assets.py` | exit 0 | **exit 0** |
| `audit_placeholders.py` | exit 1（4 MISSING） | **exit 0** |
| 配图 | 批次占位（MD5 各异） | **GenerateImage ×8** + `install_generated.py --force` |

**特有风险**：grain 别名 `maora_paper_grain_ora` 非 slot `root_grain_layer_no`；Tab/空态/Welcome hero 用 Material Icons，勿补 raster。

索引：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Ordiio/cursor-ios-batch-Ordiio-assets-align-gen-20260706.md`。

---

## 87-0706 四包：磁盘有 PNG 但 lib 未引用

| 项 | 说明 |
|----|------|
| **现象** | `audit_assets.py` 报 unused · 磁盘有 `placeholder` / `empty_state` / `grain` 等 PNG 无 Dart 引用 |
| **根因** | Phase6 占位图未替换；Designer 产出 slot 图但 lib 改 Material Icons；manifest live 条数 > 实际引用 |
| **修复** | `find assets -name '*.png'` 对照 lib + seed JSON；删孤儿或补引用；Ordiio 上架前替换 Phase6 placeholder（6/14 未引用） |
| **案例** | Nailoo · Ordiio · Swaioo audit fail · Paiooi 对照 8/8 — [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包横向回归-20260706]] |

---

## 清理 checklist（单包）

- [ ] `find assets -name '*.png'` 与 lib + seed JSON 引用集对照（含 `*Asset*`、`thumbPath`、`steps[]` 等 tutorial manifest 字段）
- [ ] 删 layout slot / 孤儿占位；清 `assetSlots`、孤儿 Dart 常量
- [ ] `image_prompts.md` 头部改为 Agent GenerateImage 已落地（勿留 uniform PLACEHOLDER 文案）
- [ ] `audit_placeholders.py` exit 0；`phase9_asset_gate` True
- [ ] spot-check 每类 asset 至少 1 张非条纹占位

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
