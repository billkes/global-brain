# Nailoo Phase 7 Main Tool Flow — iter1 fix

| 项 | 结论 |
|----|------|
| Iter1 根因 A | `google_fonts`：`allowRuntimeFetching=false` 时 theme 仍直接调 `GoogleFonts.oswald/sourceSans3()` → Oswald-Bold 等 asset 缺失抛错 → Shade 空态 `No looks saved yet` Found 0。**Programmer** 已在 `NaujiThemeujConfig` 用 `allowRuntimeFetching && !FLUTTER_TEST` 回退 seed `TextTheme`（Bakioo/Skinoo 同款）；Tester 勿改 lib。 |
| Iter1 根因 B | Flow 栈深：`Save Entry` 仅 pop 到 **Style Brief**，底栏 **Bloom** 不可见 → 须 **`pageBack`** 回 Tab Shell 再 `find.text('Bloom').last`。 |
| Iter1 根因 C | **Quick Share Card** 导出后仍在 Preview 页 → **`pageBack`** 回 Entry Detail 再 tap **Export Prep Card**。 |
| Harness | `naujiRebindPlatformMocks()` 每次 pump/tap 前重申 `GoogleFonts.config.allowRuntimeFetching = false` + `naujiBypassRasterExport`。 |
| 启动 | BootGate / store 在 `FLUTTER_TEST` 下 splash=0、docs=systemTemp；`pumpWidget` 后 `naujiPumpMs(600)` + `naujiSettleBounded` 即可见 Shade 空态。 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
