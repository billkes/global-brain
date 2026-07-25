# Nailoo · Assets 审计与全量重生成

> 日期：2026-07-06  
> 产出：`output/Nailoo-Flutter/Nailoo/`  
> 批次：`task.csv` → Nailoo（活跃）

## 背景

连续三轮迭代：先 Ask 模式审计 assets；Agent 对齐 legacy 配置并补 masthead；用户要求全量替换为真实生成图而非程序化占位。

## 审计结论（最终态）

| 检查项 | 数量 | 状态 |
|--------|------|------|
| `image_prompts.json` | 10 槽 | ✅ |
| `nauji_asset_uj_paths.dart` | 10 路径 | ✅ |
| `本包资源布局.json` / `本包维度锁.json` | 10 槽 | ✅ |
| 磁盘 `assets/bundled_uj_vault_uw/nauji_skin/` | 10 PNG | ✅ |
| 缺失 | 0 | — |
| 多余 | 0 | — |
| legacy 旧路径（`tab_uj_scene_*` 等 6 槽） | 0 | 已自文档移除 |

**权威根目录**：`assets/bundled_uj_vault_uw/nauji_skin/`（`assets_prefix_bundled` + `nauji_skin` bucket）

## 配置对齐（第一轮 Agent）

- 移除 `本包资源布局.json`、`本包维度锁.json`、`image_prompts.json/md`、`资源说明.md` 中 6 条 Phase-4 legacy 占位槽
- 统一为 10 槽 `nauji_skin` 命名，与 `资源计划.md` / `nauji_asset_uj_paths.dart` 一致
- `NaujiRisoujMasthead` 接入 `naujiRisoujHeader`，缺图回退三色条纹
- 修正 `.cursor/rules/programming-style.mdc` pubspec 路径为 `assets/bundled_uj_vault_uw/`
- `.build-state.json` → `image_total: 10`

## 全量重生成（第二轮）

按 `image_prompts.json` prompt + palette 用 GenerateImage 生成 10 张，脚本后处理：

1. LANCZOS 缩放至 `recommendedSize`
2. `pngquant --quality=65-90` 压缩
3. 写入 `assets/bundled_uj_vault_uw/nauji_skin/`

| 文件 | 尺寸 | 约体积 |
|------|------|--------|
| nauji_grain_uj_shell_vt | 512×512 | 86K |
| nauji_riso_uj_hero_vt | 800×800 | 145K |
| nauji_riso_uj_header_vt | 1242×280 | 190K |
| nauji_splash_uj_veil_vt | 1242×1200 | 420K |
| nauji_welcome_uj_scrim_vt | 1242×2688 | 907K |
| nauji_empty_uj_shade_vt | 480×400 | 78K |
| nauji_empty_uj_bloom_vt | 480×400 | 74K |
| nauji_empty_uj_filter_vt | 360×280 | 38K |
| nauji_export_uj_share_vt | 900×1200 | 337K |
| nauji_export_uj_prep_vt | 900×1200 | 441K |

## 测试

- 资源替换后 `flutter test`：**2 通过 / 1 失败**
- 失败：`main_tool_flow_test` 找不到 `"French · 1"` — UI 流程/时序，与 assets 路径无关

## 可复用做法

1. **三维对账**：`image_prompts.json` ≡ `nauji_asset_uj_paths.dart` ≡ 磁盘文件，缺一不可
2. **legacy 槽清理**：Phase-4 占位路径若已被 `nauji_skin` 方案替代，须同步删 JSON/MD/维度锁，避免「文档 16、磁盘 10」漂移
3. **批量出图流水线**：GenerateImage → PIL resize → pngquant → 固定 basename 写回，路径不变则 Dart 零改

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
