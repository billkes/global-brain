# cursor-ios-batch Teavoo PM prefix align (2026-07-06)

## Finding

Teavoo Plan deliverables initially used `uhtec` (foreign batch prefix) in Technical Notes, asset paths, 产包计划 folder names, 本包视觉锁, and audit extras — while `本包代码组合.json` / `主题代码布局.txt` authoritative value is **`fttez`**.

## Root cause

Same-session batch reuse without re-reading current workspace `dartCodePrefix` before writing paths (see also `cursor-ios-batch-pm-prefix-drift-20260706.md` for Mockoo).

## Fix applied

All seven Plan deliverables + `本包资源布局.json` + `本包登记信息.json` aligned to:

- `dartCodePrefix`: `fttez`
- LIB root: `lib/fttez_teavoo/`
- dual_hub: `fttez_core/fttez_mint_vault/` (models), `fttez_surface/fttez_flux_gate/` (views)
- Architecture stubs: `fttez_ring_strip_anchor.dart`, `fttez_flux_flow_anchor.dart`
- Theme subdirs: `fttez_steep_trace/`, `fttez_voyage_leaf/`
- Asset roots: `assets/fttez/surfaces/`, `assets/fttez/glyphs/`
- skinBucket: `fttez_skin/`

## Gate rule

Before Plan gate: grep deliverables for any 4–6 letter prefix ≠ `fttez`; `本包登记信息.json` `codeAntiCorrelation.dartCodePrefix` must match every `assetBrief` path.

## Teavoo product anchors (unchanged)

- Drawer-first + minimal bottom 3 tabs; PM tab names map to drawer/bottom chrome per visual lock.
- Signature: tap-hold 500ms pinned strip reorder; max 8; persist `pinned_strip_v1`.
- Monetization hook: custom toolbar layout save after `toolbar_free_v1` exhausted → 12 coins.
- Export: single WYSIWYG year reconciliation card; free tier `free_remaining_v1` (3) then 18 coins.

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
