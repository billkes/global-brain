# Fanioo Designer — navy+gold deck + chrome shell pattern

**Date:** 2026-07-03 · **Package:** Fanioo (cursor-ios-batch)

## Visual lock summary

- **colorTemperature:** Deep navy `#0B1F3A` surface stack + gold `#C9A227` secondary for export/countdown accents; dark mode lifts primary to `#4A6FA5` for AA on buttons.
- **shapeLanguage:** 20 pt slab strokes replace hairline borders—lane left-accent on cards, hex icon frames, segment pill outline.
- **navigationPattern:** Floating segmented 3-tab pill (28 pt radius, gold `AnimatedPositioned` slider) + contextual side hex icons (`Icons.add` Runway, `Icons.filter_list` Vaultline). Single Shell `Scaffold` owns FAB—do not nest in PageView children.
- **heroVisualMotif:** One centered liquid-chrome raster in `GlobalBackground` @ 15% light / 12% dark; forbid per-page corner doodles.
- **interactionFlavor:** Pull-refresh uses custom chrome ring 360° spin (600 ms), not default `CircularProgressIndicator`.
- **iconStyle:** Material Icons only, each in 44×44 hex with 20 pt outline—PM tab names kept verbatim.
- **Empty states:** Icon-only (`Icons.bookmark_border` / `Icons.inventory_2_outlined`); calm zen whitespace, `Center`+`mainAxisSize.min`—not fixed top padding.

## Programmer pitfalls to recall

1. **Transparent shell:** `ColoredBox(surface)` → grain 5% → chrome accent → transparent tabs; push routes wrap same GlobalBackground.
2. **375 pt Wrap:** Lane chips, composer photo row, filter occasion chips, export action band—all `Wrap` or horizontal scroll.
3. **Export WYSIWYG:** Single 1080×1440 prep card widget inside `RepaintBoundary`; preview scales via `FittedBox` only.
4. **Splash Variant C:** Top lane chips + centered wordmark; read `Theme.of(context)`—no hardcoded dark splash.

## Asset paths (lib-first)

5 rasters under `本包维度锁.json` roots (`bundle_root_bn/` …); no tab/empty/IAP icon PNGs. Export frame + chrome accent are theme-critical—generate real art in Phase 9, not stripe placeholders.

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
