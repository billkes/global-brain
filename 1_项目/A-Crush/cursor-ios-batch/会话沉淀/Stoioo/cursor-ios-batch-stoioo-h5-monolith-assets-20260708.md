# Stoioo h5_monolith Phase Assets（2026-07-08）

## 结论

`h5_monolith` 包 Auditor 通过后 `assets/` 仍可能 **0 PNG**；Assets Agent 必须以 `资源计划.md` → **H5 Vault Image Slots**（+ `entry.htm` 内 `rvszp_panels/*.png`）为权威引用集，**不能**仅看 `image_prompts.json`（往往只有 1 条 Flutter `retry_illustration`）。

| 指标 | 值 |
|------|-----|
| H5 vault PNG | **4/4** GenerateImage + PIL 精确尺寸 |
| Flutter retry | **1/1** `rvszp_panel_retry_offline.png` |
| 删 UNUSED | **0**（初盘无 PNG） |
| `audit_assets.py` | exit 1（4 vault UNUSED 误报 — 不扫 `entry.htm`） |
| `audit_placeholders.py` | exit 0（manifest 仅 1 live） |
| AppIcon | 跳过 |

## 槽位

`splash_mark` · `welcome_hero` · `export_frame` · `empty_teaser`（`资源计划` 保留，entry 未引用 v1 仍须生成）

## 踩坑

1. **GenerateImage `aspect_ratio` 无 `4:5`**：`export_frame` 用 `3:4` 出图后 PIL `LANCZOS` 缩到 `1080×1350`。
2. **monolith 引用在 htm 字符串**：`rg 'rvszp_panels/.*\\.png' assets/*_vault/*_entry.htm` 补全 lib 之外的引用集。
3. **palette**：vault 用视觉锁 `#121820` / `#2EE59D`；Flutter retry 用 `image_prompts` 暖色 `#E4DCCC` 锚点。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 同型：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-vault-assets-gen-20260707]]
