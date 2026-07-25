# Ordiio Phase 7 Main Tool Flow — Iteration 2

| 项 | 结论 |
|----|------|
| Iter1 根因链 | `GoogleFonts` CDN 关但 theme 仍调 `GoogleFonts.*` → VM 抛 Fredoka/Nunito 异常 → Splash 1600ms 后 `ZoneAtlas` Found 0（Programmer 已在 `maora_theme_config.dart` 按 `allowRuntimeFetching` 回退 seed `TextTheme`）。 |
| Iter2 Tester | Splash **`maoraPumpMs(1900)` + `maoraWaitForText('ZoneAtlas')`** 替代固定 1800ms + 盲 `expect`；SnackBar 断言改 **`maoraWaitForText`**；`maoraTapText` 先 **`maoraClearSnacks()`** 防遮挡 Export/Save。 |
| Harness | mock prefs/path/image_picker/record/permission/gal/IAP + `maoraBypassRasterExport`；`maoraRebindPlatformMocks()` 在 `pumpWidget` 后；勿 `disableAnimations()` / 勿无 cap `pumpAndSettle`。 |
| Flow 断言 | Habit Fit **87**（Weekly+Refresh+kitchen+note，非文档 78）；Session cadence **`Weekly` 用 `.last`**；`pageBack` ×3 回 Tab；free tier `3→2`。 |
| lib | Phase 7 Tester **勿改 lib**；Programmer 已修 splash/boot/MobX runInAction/export layout。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
