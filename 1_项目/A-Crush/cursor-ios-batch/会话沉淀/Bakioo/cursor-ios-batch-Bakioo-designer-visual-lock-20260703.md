# Bakioo Designer — cloud lilac pager shell + masked hero pattern

**Date:** 2026-07-03 · **Package:** Bakioo (cursor-ios-batch)

## Visual lock summary

- **colorTemperature:** Cloud lilac `#6B5B95` / `#B8A8E8` (dark) on dove gray `#F2F0F4` / `#1A1820` surfaces; WCAG AA via onSurface pairs.
- **shapeLanguage:** 10° slanted leading panel + **0 pt bottom radius** (sharp base); cards read as shelf slots.
- **navigationPattern:** **PageView horizontal pager + dot indicator** (deck overrides PM bottom-nav wording); Shell `Scaffold` owns FAB — not inside PageView children.
- **heroVisualMotif:** One centered masked-hex watermark in GlobalBackground @ 14% light / 11% dark; recipe photos use same mask clip — no per-page corner stickers.
- **interactionFlavor:** Tap TweenSequence 1→0.94→1.02→1; PageView snap 320 ms with velocity-aware dot width — **no** `easeOutBack` wrapping TweenSequence.
- **iconStyle:** Material Icons only; 40×40 halftone dot halo + filled glyph for primary actions.
- **Empty states:** Icon-only (`Icons.bakery_dining` / `inventory_2_outlined`); gentle discovery copy from PM; `Center`+`mainAxisSize.min`.

## Programmer pitfalls to recall

1. **Transparent shell:** `ColoredBox(surface)` → grain 5% → masked hero → transparent tabs; **all push routes** wrap same GlobalBackground.
2. **375 pt Wrap:** Difficulty chips, bake-type filters, compose action band, weekend selected chips, batch tag capsules — Wrap or horizontal scroll.
3. **Export WYSIWYG:** Single 1080×1440 weekend plan widget in `RepaintBoundary`; preview scales via outer `FittedBox` only.
4. **Splash Variant B:** 55/45 split; read `Theme.of(context)` — no hardcoded dark splash in light system mode.
5. **Asset roots:** `assets/panel_raster_it/` per `本包维度锁.json` — 6 rasters, no tab/empty/IAP icon PNGs.

## PM ↔ deck fusion note

PM Screen Inventory tab names (Heatshelf/Crumbvault/Batchroom) and Material icon names preserved; **navigation chrome** follows deck pager+dots, not traditional BottomNavigationBar.

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
