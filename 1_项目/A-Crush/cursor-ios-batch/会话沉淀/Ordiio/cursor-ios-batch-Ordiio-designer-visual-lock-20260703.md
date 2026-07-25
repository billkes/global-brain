# Ordiio Designer — pastel candy 5-slot shell + instant-cut fusion

**Date:** 2026-07-03 · **Package:** Ordiio (cursor-ios-batch)

## Visual lock summary

- **colorTemperature:** Candy-rose `#C45C6A` + cream `#FFFBF5` / dark `#1F1A18`; WCAG AA via explicit `onPrimary` / `onSurface` pairs; chips use `primary`+`onPrimary` not M3 gray-brown.
- **shapeLanguage:** Circle-first — 24 pt cards, circular 72 pt list thumbs, pill chips, `centerDocked` 56 pt FAB.
- **navigationPattern:** **5-position bottom bar + center FAB** (deck overrides PM 3-tab wording): ZoneAtlas | TipShelf | FAB (`add_circle`) | **Checklist Deck** (export hub) | OrderVault; single Shell `Scaffold` owns FAB.
- **heroVisualMotif:** Lifted dual-shadow cards + centered soft-circle cluster raster in GlobalBackground @ 16%/12% — no per-page corner stickers.
- **typographyPersonality:** Fredoka display + Nunito Sans body via `google_fonts`.
- **interactionFlavor:** **Instant cut** — 0 ms routes/tabs/dialogs; no stagger; forbid `easeOutBack` route curves.
- **iconStyle:** Material `(built-in)` duotone = stacked `*_outlined` + filled @ 72% primary.
- **emptyStateTone (PM):** First-run checklist copy with **icon only** (`Icons.checklist_rtl_outlined`) — no raster illustration.

## PM ↔ deck fusion

PM tabs ZoneAtlas / TipShelf / OrderVault → slots 1, 2, 5. Slot 4 **Checklist Deck** surfaces `Export Last Checklist` + free-tier counter. Center FAB → `Log Space Progress`. All 22 PM screens laid out; no 功能文档.md edits.

## Programmer pitfalls to recall

1. **375 pt Wrap:** Zone segments (6), technique strip, Remix segment rows, filter chips, Remix action band — horizontal scroll or Wrap.
2. **Transparent shell:** `ColoredBox(surface)` → grain 5% → hero circles → transparent tabs; **all push routes** wrap same GlobalBackground.
3. **Shell FAB:** FAB on Shell Scaffold only — not inside IndexedStack child (Global Brain Tab FAB pitfall).
4. **Export WYSIWYG:** `RepaintBoundary` on 3:4 checklist card widget only; preview `FittedBox` outside.
5. **Asset roots:** `assets/panel_raster_bn/` per `本包维度锁.json` — 8 rasters, zero icon PNGs; prefix `maora`.
6. **Instant motion:** Do not apply `flutter_animate` stagger or Material fade routes — conflicts with visual lock.

## Splash

Variant **C** — top-chip + wordmark; read `Theme.of(context)` — no hardcoded dark splash in light system mode.

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
