# Skinoo Phase 7 Main Tool Flow — Iteration 2

| 项 | 结论 |
|----|------|
| Iter1 根因 | `GoogleFonts` CDN 关但 theme 仍调 `GoogleFonts.*` → 布局异常 → Splash 1800ms 后 `Welcome to Skinoo` Found 0（Programmer 已在 `ikbsy_theme_iks_hub_me.dart` 按 `allowRuntimeFetching` 回退 seed `TextTheme`）。 |
| Iter2 Tester | Splash **`ikbsyPumpMs(1900)` + `ikbsyWaitForText('Welcome to Skinoo')`** 替代固定 2200ms + `expect`；Export 用 **`Key('iks_save_export_me'/'iks_polish_export_me')`** + `ikbsyWaitForText` 等 SnackBar；harness init 再设 **`GoogleFonts.config.allowRuntimeFetching = false`**。 |
| Harness | mock prefs/path/image_picker/record/permission/gal/IAP + `iksBypassRasterSaveMe`；勿 `disableAnimations()` / 勿 `pumpAndSettle` 无 cap。 |
| Free tier 断言 | Export preview 三次 gate：Save→Polish→Save，`Free uses remaining: 3→2→0`。 |
| lib | Phase 7 Tester **勿改 lib**；Programmer 已修 splash/boot/sheet/SnackBar/export layout。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
