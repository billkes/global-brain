# cursor-ios-batch Teavoo Programmer (2026-07-06)

## 结论

- **资产根路径**：实现以 `assets/fttez/surfaces/` + `assets/fttez/glyphs/` 为准（对齐 PM prefix-align）；`pubspec` 勿沿用脚手架 `surface_raster_bn` / `glyph_raster_js` 占位根。
- **dual_hub + Provider 简单 MV**：`fttez_core/fttez_mint_vault`（模型/存储/IAP）+ `fttez_surface/fttez_flux_gate`（路由）+ 主题子目录 `fttez_steep_trace` / `fttez_voyage_leaf`；单 `FttezAppNotifier` + `FttezIapNotifier`，无 presenter 层。
- **Shell 底色**：主壳 `Stack` 首层 `ColoredBox(color: Theme.of(context).colorScheme.surface)` + metal grain + 透明 `Scaffold`（对齐 audit_shell_background 文本匹配）。
- **IAP**：Steep00–18 全量 catalog；lazy init on `/store`；无 Timer/timeout；促销区 `Stack(clipBehavior: Clip.none)` 角标。
- **导出**：单 `FttezExportCard` builder；预览 `FittedBox` + `RepaintBoundary` `pixelRatio: 3`；`free_remaining_v1` 成功后扣减，否则 18 coins。
- **notifyListeners**：UI 层禁止直接调 `ChangeNotifier.notifyListeners()`，须经 notifier 公开 setter 方法。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
