# Wardio Designer — oat+taupe drawer shell + statistics-forward empty

**Date:** 2026-07-03 · **Package:** Wardio (cursor-ios-batch)

## Visual lock summary

- **colorTemperature:** Oat milk `#F7F2EA` surface + taupe `#7A6654` primary; dark lifts primary to `#C4B5A5` for AA buttons.
- **shapeLanguage:** Flow panels 18 pt radius + staggered divider insets (0→12→24 pt)—not grid slabs.
- **navigationPattern:** Drawer with Workspace / Metrics / Account / Legal sections replaces PM bottom nav while keeping BlendDesk / PulseGrid / Capsule Cove IndexedStack destinations.
- **heroVisualMotif:** Full-screen semi-transparent paper+grain rasters in GlobalBackground (`BoxFit.cover`); light grain 18% / paper 14%, dark grain 14% / paper 10% with `softLight` tint — forbid centered square hero or per-page corner stickers.
- **typographyPersonality:** DM Serif Display 56 pt KPI numerals + Source Sans 3 body; tabular figures on all metrics.
- **interactionFlavor:** Uniform 450 ms `easeInOut` (drawer, push, chips, sparkline draw)—not mixed 280/600 ms.
- **emptyStateTone (PM):** Statistics-forward with **icon only** (`Icons.analytics_outlined` / `Icons.dashboard_outlined`)—KPI placeholders show `0` / `—` before CTA; never whimsical illustration.

## Programmer pitfalls to recall

1. **PM vs Designer nav:** 功能文档 says bottom tabs; 本包视觉锁 drawer is authoritative—implement drawer shell + same three bodies; map PM Material tab icons to drawer rows (`Icons.style`, `Icons.dashboard`, `Icons.person_outline`).
2. **Transparent shell:** `ColoredBox(surface)` → full-screen grain + paper (`BoxFit.cover`, theme opacity/tint) → transparent scaffolds; wrap all push routes.
3. **375 pt Wrap:** Season chips, quick-action toolbar (6 items), Compose tag rows, export action band—all Wrap or horizontal scroll.
4. **Shell FAB:** Single Scaffold owns `Icons.add` FAB on BlendDesk only—do not nest in PageView child.
5. **Export WYSIWYG:** One 3:4 RepaintBoundary card widget; capsule vs weekly use separate frame rasters.
6. **Asset roots:** Use `本包维度锁.json` paths `assets/panel_raster_tj/`—7 panel rasters, zero icon PNGs.

## Asset paths (lib-first)

7 rasters under `panel_raster_tj/`; icons Material Symbols Outlined only. Phase 9 must generate real paper/grain art—not stripe placeholders.

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
