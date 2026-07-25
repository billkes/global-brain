# Swaioo Designer — blush linen glass + bottom-sheet-first fusion

**Date:** 2026-07-03 · **Package:** Swaioo (cursor-ios-batch)

## Visual lock summary

- **colorTemperature:** Blush haze `#B86B7A` + linen `#FAF6F0` / dark `#1A1614`; WCAG AA via explicit `onPrimary` / `onSurface` pairs; tier chips use `primary`+`onPrimary` not M3 gray-brown FilterChip defaults.
- **shapeLanguage:** Radial segmented sectors + central pivot — 8 pt hub dot, dashed 24 pt ring, asymmetric glass card radii (pivot corner 28 pt BL).
- **navigationPattern:** **Icons-only bottom bar** (deck overrides PM tab label text): `Icons.library_music` / `Icons.calendar_today` / `Icons.military_tech`; neumorphic selected pill; no FAB.
- **heroVisualMotif:** Glassmorphism cards — `BackdropFilter` blur 14, surface @ 72%, rim outline; centered `swuva_glass_uv_hero_tt.png` in GlobalBackground @ 15%/12%.
- **typographyPersonality:** Libre Baskerville display/title + DM Sans body via `google_fonts`.
- **interactionFlavor:** **Bottom sheet first** — Quick Fill, Save to Library, Tempo/Formation review, diagram picker, voice recorder as sheets; coin/permission/delete remain glass AlertDialogs per PM.
- **iconStyle:** Material `(built-in)` neumorphic soft — 44×44 embossed wells, 22–24 pt glyphs; **no raster tab/action icons**.
- **emptyStateTone (PM):** Encouraging coach copy with **icon only** — no raster illustration.

## PM ↔ deck fusion

PM tabs RhythmPack / Weekflow / FlairHall map to icons-only shell. Signature Quick-Fill + calendar save + checklist export unchanged in flow. All 25 PM screens + loading/success/error overlays laid out. Asset root `assets/raster_uv_vault_tt/` — 14 rasters (5 surface + 9 pack covers), zero icon PNGs; prefix `swuva`, infix `uv`.

## Programmer pitfalls to recall

1. **375 pt Wrap:** Difficulty chips, pack detail action band, Weekflow week strip, sort toolbar — horizontal scroll or Wrap.
2. **Transparent shell:** `ColoredBox(surface)` → grain 6% → radial hero → transparent tabs; **all push routes** wrap same GlobalBackground.
3. **No Shell FAB:** Single Scaffold body + bottomNavigationBar only.
4. **Export WYSIWYG:** `RepaintBoundary` on 3:4 checklist card widget only; preview `FittedBox` outside; skeleton shimmer ≤300 ms.
5. **Bottom sheet TextField:** Stateful sheet widget; defer controller disposal; `SingleChildScrollView` for keyboard.
6. **Coin Store:** Regular 2-col grid + Limited horizontal promo — two distinct section shapes (audit compliance).
7. **Insufficient coins navigation:** `MaterialPageRoute` to Coin Store — do not `pushNamed` unless route registered.

## Splash

Variant **B** — 55/45 split; read `Theme.of(context)` — no hardcoded dark splash in light system mode.

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
