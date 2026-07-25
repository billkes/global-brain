# Skinoo Designer — ocean+slate hub shell + scale-in modals

**Date:** 2026-07-03 · **Package:** Skinoo (cursor-ios-batch)

## Visual lock summary

- **colorTemperature:** Cool ocean `#256B84` + slate `#5B7088` on `#F2F6F9` surface; dark lifts primary to `#6EB5D4` for AA buttons.
- **shapeLanguage:** Hand-drawn organic blobs — asymmetric radii 22/14/22/10 pt; hard shadow offset (4,6) blur 0 + back blob layer (+6,+8).
- **navigationPattern:** Hub home (Glowplan) + push deep screens; 3-tab bottom bar; Shell FAB `CupertinoIcons.add` on tab 1 only.
- **heroVisualMotif:** One centered blob raster in GlobalBackground @ 14% light / 11% dark; forbid per-page corner stickers.
- **typographyPersonality:** Roboto Slab headlines + Source Sans 3 body; tabular figures on donut KPI.
- **interactionFlavor:** Scale-in modals/sheets 0.88–0.92→1.0 @ 320–350 ms easeOutCubic — not slide-only.
- **iconStyle:** Cupertino default `(built-in)` only — PM Material icon names in 功能文档 are logical; map to `CupertinoIcons.*`.
- **emptyStateTone (PM):** Warm minimal greeting with **icon only** (`CupertinoIcons.tray` / `bookmark` / `cube_box`) — no raster illustration.

## Programmer pitfalls to recall

1. **375 pt Wrap:** Glowplan quick-action row, season chips, export preview toolbar, filter chip sheets — all Wrap or horizontal scroll.
2. **Transparent shell:** `ColoredBox(surface)` → grain 6% → centered blob hero → transparent scaffolds; wrap all push routes (Export Preview, GemStore, details, Legal, Report).
3. **Shell FAB:** Single Scaffold owns FAB on Glowplan — do not nest in PageView child (Global Brain Tab FAB pitfall).
4. **Export WYSIWYG:** `RepaintBoundary` wraps season summary card widget only; separate frame rasters for season vs combo mini-card.
5. **Asset roots:** Use `本包维度锁.json` paths `assets/bundle_root_it/` — 6 rasters, zero icon PNGs.
6. **Scale-in motion:** Dialogs/sheets use scale+fade — do not use only Material default slide if it conflicts with visual lock.

## Asset paths (lib-first)

6 rasters under `bundle_root_it/` (`bundle_tex_lane_kp` + `bundle_ui_lane_me`); icons Cupertino only. Phase 9 must generate real ocean/grain/blob art—not stripe placeholders.

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
