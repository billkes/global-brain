# Flutter 图片资源对齐踩坑

> 通用流程见 `02_audit_risk/a面研发checklist/03-Flutter图片资源对齐/SKILL.md`  
> 案例：Treloo（87-0701）`03_inbox/Treloo-20260630-A面修复索引.md` §7 · Petloo（87-0701）`03_inbox/Petloo-20260701-A面索引.md` §Assets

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

**Petloo 特有风险**：Phase10 通过时，manifest 验的是 layout slot，**运行时 8 张 `teqpe_*` 仍可全是 uniform 条纹 PLACEHOLDER**（10 同 MD5）。须按 `TeqpeAssetPathsqe` 重写 manifest 并 Agent 补图。索引 `03_inbox/Petloo-20260701-A面索引.md` §Assets。

---

## 清理 checklist（单包）

- [ ] `find assets -name '*.png'` 与 lib + seed JSON 引用集对照
- [ ] 删 layout slot / 孤儿占位；清 `assetSlots`、孤儿 Dart 常量
- [ ] `image_prompts.md` 头部改为 Agent GenerateImage 已落地（勿留 uniform PLACEHOLDER 文案）
- [ ] `audit_placeholders.py` exit 0；`phase9_asset_gate` True
- [ ] spot-check 每类 asset 至少 1 张非条纹占位
