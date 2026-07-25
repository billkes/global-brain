# Nailoo Designer — sand dune risograph + feed→article fusion

**Date:** 2026-07-03 · **Package:** Nailoo (cursor-ios-batch)

## Visual lock summary

- **colorTemperature:** Sand dune `#F5E6D0` + espresso `#5C4033` / dark `#1A1410`; WCAG AA via explicit `onPrimary` / `onSurface` pairs; chips use `primary`+`onPrimary` not M3 gray-brown.
- **shapeLanguage:** Sharp rectangular **0–4 pt** only — 2 pt chips/fields, 4 pt cards/sheets; **square FAB** 56×56 (not circle); risograph hard offset +3+3 stack, no blur shadow.
- **navigationPattern:** **Feed list home → fullscreen article view** fused with PM 3-tab: Shade = chip feed home; Style Brief + Entry Detail = risograph masthead article pushes; Bloom/Profile unchanged tab roots.
- **heroVisualMotif:** Retro risograph headers — 3-stripe band + halftone raster on article tops, export cards, GlobalBackground center watermark @ 14%/10%.
- **typographyPersonality:** Oswald condensed display + Source Sans 3 body via `google_fonts`.
- **interactionFlavor:** **Minimal no animation** — 0 ms routes/tabs/dialogs/sheets; disable `AnimatedSwitcher`/stagger/Hero; conflicts with default `Flutter UI规范.md` micro-animations — **visual lock wins**.
- **iconStyle:** `font_awesome_flutter ^10.4.0` Regular (hand-drawn sketch stroke); replaces PM Technical Notes Material-only tab icons.
- **emptyStateTone (PM):** Hand-drawn doodle → **raster illustrations only** (`nauji_empty_uj_*`) — icon OR image rule: choose image, never both with icon font.

## Asset roots

- `assets/bundled_uj_vault_uw/nauji_skin/` per `本包维度锁.json` — 10 rasters, zero icon PNGs; prefix `nauji`, infix `uj`.

## Programmer pitfalls to recall

1. **375 pt Wrap:** Shade style chips, Save Entry season/palette rows, Bloom season bar, Entry Detail export row — horizontal scroll or Wrap.
2. **Transparent shell:** `ColoredBox(surface)` → grain 5% → risograph hero → transparent tabs; **all push routes** wrap same GlobalBackground.
3. **Shell FAB:** FAB on Shell Scaffold only — Shade tab `FontAwesomeIcons.plus` (Global Brain Tab FAB pitfall).
4. **Export WYSIWYG:** `RepaintBoundary` on 3:4 share/prep card widget only; preview `FittedBox` outside; **no ListView inside fixed 3:4 card** (Runioy export pitfall).
5. **Instant motion:** Do not apply `flutter_animate` stagger, fade routes, or scale-in sheets — visual lock 0 ms.
6. **Empty states:** Use raster doodles — do not fall back to `Icons.*` for Shade/Bloom/filter empty.

## Splash

Variant **B** — 55/45 split; read `Theme.of(context)` — no hardcoded dark splash in light system mode.

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
