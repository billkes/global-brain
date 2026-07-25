# Paiooi PM/UI plan — side-rail tool shell pattern

**Date:** 2026-07-04  
**Context:** Paiooi Phase 1 (formaldehyde / reading-nook renovation tool) locked **side rail + bottom sheet menu** navigation with **accordion NookLedger** and **category-tree BandTree**, distinct from bottom-tab-only tool shells.

## Takeaway for future tool packs

When PM deck draws `navigationPattern: Side rail + bottom sheet menu`, Phase 4 must use a **single shell Scaffold** with fixed left rail (≈72pt) and AppBar **More** → action bottom sheet—not a standard `BottomNavigationBar` plus nested inner FAB stacks. Push routes still need GlobalBackground wrapper (same as Runioy/Fanioo route-map pattern).

## Registry differentiation

Tab names **BandTree / NookLedger / CalmDesk** plus deck combo (category tree + double-tap edit + seasonal recap + shortcut unlock + bold typographic empty) should stay unique in contentpack-registry to reduce 4.3 registry-field collision risk noted in `0630-4.3复盘结论.md`.

## Assets

Only five raster slots (grain, geo pattern, splash scrim, two export frames); empty states icon-only per bold typographic deck—skip empty_state PNG slots to avoid Phase10 orphan placeholders.

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
