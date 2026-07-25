# Skinoo assets lib-first 对齐 + Agent GenerateImage — 2026-07-03

**Package:** Skinoo · **Repo:** `cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

## 问题模式（Inkloo/Petloo 变体）

1. Phase3 `assetSlots` 写入 6 张 layout 占位（tab_scene×3、root_grain、welcome_hero、empty_state）。
2. 实现改 Cupertino icon + `IkbsyAssetIksLaneby` 6 别名路径 → lib 只引用 6 张。
3. Phase10 `render_image_prompts_local.py` 对 manifest 12 条全量程序化 render → **live 6 张仍是三横条/渐变占位**，gate True 不可信。
4. `audit_placeholders.py` exit 0（MD5 各异）≠ 真图；须 Agent 目视 + GenerateImage。

## 对齐操作

| 步骤 | 动作 |
|------|------|
| 1 | 以 `IkbsyAssetIksLaneby` + `Image.asset` 引用为准建引用集 |
| 2 | 删 6 张 slot PNG（lib 未引用） |
| 3 | `image_prompts.json` 缩至 6 live；`assetSlots: []` |
| 4 | Agent **GenerateImage ×6**（禁止 cp 占位 / 禁止仅改 manifest） |
| 5 | `install_generated.py --force <project> <gen_dir>` |
| 6 | `audit_assets.py` + `audit_placeholders.py` + spot-check 目视 |

## Skinoo 对照表

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 12 | 6 |
| manifest live | 12 | 6 |
| layout slot | 6 | 0 |
| `audit_assets.py` | exit 1（6 UNUSED） | **exit 0** |
| 占位风 | 三横条 grain + 通用渐变框 | Agent 纸纹/海洋 scrim/导出框 |

## 保留 6 张

`ikbsy_grain_iks_shell_kp` · `ikbsy_blob_iks_hero_kp` · `ikbsy_welcome_iks_scrim_me` · `ikbsy_splash_iks_veil_me` · `ikbsy_export_iks_season_me` · `ikbsy_export_iks_combo_me`

## 复用提示

- Tab/Welcome/空态无 raster 时，删 slot + 清 `assetSlots`，勿保留 manifest 12 条。
- `install_generated.py` 统一 resize 1024×1024；竖屏 scrim 用 `BoxFit.cover` 可接受。
- 索引：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-assets-agent-gen-20260703.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
