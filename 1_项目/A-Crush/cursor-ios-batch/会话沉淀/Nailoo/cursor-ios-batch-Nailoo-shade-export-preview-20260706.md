# Nailoo · Shade 空态 + 导出预览美化与逻辑修复

> 日期：2026-07-06  
> 包：`output/Nailoo-Flutter/`  
> 关联：Phase 7 主流程、导出卡 WYSIWYG

## 背景

用户反馈 Shade 页「2 looks saved」但中间大片空白；后续要求美化预览卡（Quick Share / Salon Prep），并审查预览计费逻辑。

## 根因

### Shade Tab 空荡

- `nauji_shade_uj_tab.dart` 非空分支仅 `SizedBox(height: 96)`，未实现视觉蓝图要求的 **compact feed hint copy**。
- 已保存条目列表在 **Bloom** Tab，Shade 为工具首页。

### 导出预览观感差

- Share 卡照片 `BoxFit.contain` 留白大；Prep 卡缩略图 64×64、清单区过暗、中间空白多。

### 预览逻辑边界问题

| 问题 | 影响 |
|------|------|
| 卡片 200ms 合成前 Save 可点 | 先扣费再失败再回滚，体验差 |
| `naujiCharged == false` 静默返回 | 用户无反馈 |
| `entry == null` 白屏 | 条目删除后预览空白 |
| Bloom Backup 失败只退 coins | 免费次数消耗无法退回 |

## 改动摘要

### Shade Tab（`nauji_shade_uj_tab.dart` + `nauji_tab_uj_shell.dart`）

- 非空态：Saved folio 计数条 + 风格分布 chips + Bloom 引导 risograph 卡 + Recent looks 预览（最多 3 条）+ Open Bloom CTA。

### 导出卡合成（`nauji_export_uj_compose.dart`）

- **Share**：照片 cover、奶油色 footer（标题/色板条/日期）、收紧 safe inset。
- **Prep**：Hero 行（84×84 图+标题+chips）、Product note / Inspiration 分区、浅色 checklist 面板。

### 预览页（`nauji_export_uj_share.dart` / `nauji_export_uj_prep.dart`）

- 外包 `NaujiRisoujStackCard` 叠层阴影；`RepaintBoundary` 仍只包卡片本体（导出 WYSIWYG 不变）。

### 逻辑修复

- Save 按钮：`naujiOnujTap` 需 `_naujiReadyuj && !_naujiSavinguj`。
- `_naujiSaveujPhotos` 入口守卫 `!_naujiReadyuj`。
- 扣费失败 SnackBar：`Could not complete export. Try again.`
- 条目缺失：SnackBar `Look no longer found` + `Navigator.maybePop`。
- 新增 `NaujiExportujGate.naujiRestoreujExportCharge`；Bloom Backup 失败时按 free/coins 正确回滚。

## 验证结论（逻辑审查）

| 规则 | 状态 |
|------|------|
| 预览免费，仅 Save 收费 | ✅ |
| 前 3 次免费无确认 | ✅ |
| 保存/权限失败回滚 | ✅（修复后） |
| RepaintBoundary 不含预览阴影 | ✅ |

测试：`main_tool_flow_test` 覆盖 share→prep 免费递减；`naujiBypassRasterExport` 不测真实 PNG 栅格。

## 涉及文件

- `lib/.../nauji_shade_uj_tab.dart`
- `lib/.../nauji_tab_uj_shell.dart`
- `lib/.../nauji_export_uj_compose.dart`
- `lib/.../nauji_export_uj_share.dart`
- `lib/.../nauji_export_uj_prep.dart`
- `lib/.../nauji_export_uj_gate.dart`
- `lib/.../nauji_bloom_uj_tab.dart`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
