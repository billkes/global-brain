# Nailoo Programmer — Provider MVC + sand risograph shell

**Date:** 2026-07-03 · **Package:** Nailoo (cursor-ios-batch)

## Implementation notes

- **Architecture:** Provider `ChangeNotifier` in `nauji_nova_slot_leaf/` (wallet + IAP lane); models in `nauji_ring_gate_leaf/`; views in `nauji_drift_lane_leaf/`; shell/theme in `nauji_shell_uj_lane/` + flow in `nauji_flow_uj_hub/` (≥2 theme subdirs under `lib/nauji_nailoo/`).
- **IAP:** Hardcoded `NaujiIapujCatalog` 00Polish–19Polish; lazy init on GemStore entry; `ModalBarrier` overlay; cancel/duplicate silent finish; no `.timeout()` / Timer.
- **Export gating:** Shared `free_remaining_v1` pool; charge only after confirm; restore free/coins on Photos save failure via `naujiRestoreujFreeExport()`.
- **Shell:** `NaujiGlobalujBackground` = ColoredBox(surface) + grain 5% + risograph hero (hidden dark); FAB on tab shell Scaffold only (Shade).
- **Legal:** wkwebview 3.17 override + `setOnHttpAuthRequest` + post-frame `loadRequest`.
- **Assets:** 10 PNGs under `assets/bundled_uj_vault_uw/nauji_skin/` per visual lock (lib paths authoritative over layout slot placeholders).

## Pitfalls applied

- 375pt chip rows → horizontal scroll / Wrap
- Push routes wrap GlobalBackground (transparent Scaffold)
- RepaintBoundary on 3:4 export card only (no ListView inside fixed card)
- Empty states raster-only (no icon font)
- GemStore Regular grid + Promo horizontal scroll (dual section, not same list)

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
