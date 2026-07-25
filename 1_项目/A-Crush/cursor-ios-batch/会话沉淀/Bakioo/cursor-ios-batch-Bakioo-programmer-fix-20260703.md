# Bakioo Programmer Phase 7 fix — Main Tool Flow export

| 项 | 结论 |
|----|------|
| **Sliver + IntrinsicHeight** | `KaibuSlantKabCardiu` 在 `Heatshelf` `SliverList` 内用 `IntrinsicHeight`+`Row(stretch)` → `BoxConstraints h=Infinity`；改 `foregroundDecoration` 左色条，勿在 lazy sliver 子项用 IntrinsicHeight。 |
| **google_fonts + test** | `allowRuntimeFetching=false` 时 **勿调用** `GoogleFonts.*()`（会抛 asset 缺失）；用 `ThemeData.textTheme` 作 fallback。 |
| **RepaintBoundary.toImage → toByteData** | VM widget test 中 `toImage` 可完成但 **`toByteData` 常挂起**；Main Tool Flow 导出应在 `TestWidgetsFlutterBinding` 下走 fallback PNG，真机仍 `pixelRatio:3` 全链路 capture。 |
| **Async squash button** | `KaibuSquashKabButtoniu.kabOnPressed` 改 `FutureOr<void>`，`if (kabResult is Future) await kabResult`，否则 export 未结束 test 已 assert SnackBar。 |
| **Gal harness** | 除 MethodChannel mock 外，可 `GalPlatform.instance = final class Fake extends GalPlatform` 绕过 `putImageBytes` 通道。 |
| **Weekend plan 单食谱** | export 层 `_kabSelectedRecipes` 在 ids 未 resolve 且仅 1 条 active 时 fallback，避免 silent early return。 |

**案例：** Bakioo `main_tool_flow_test.dart`（2026-07-03）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
