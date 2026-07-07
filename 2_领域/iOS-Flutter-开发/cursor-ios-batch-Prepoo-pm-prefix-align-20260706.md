# cursor-ios-batch Prepoo PM prefix align (2026-07-06)

## Finding

Prepoo Plan deliverables initially used **`eripa`** prefix and invented MVVM folder names (`eripa_http_vault`, `eripa_lane_ring`, `eripa_nova_wave`) while `本包代码组合.json` authoritative value is **`erbpv`** with locked folders `erbpv_ember_pulse`, `erbpv_quill_dock`, `erbpv_pulse_mesh`.

## Root cause

Same-session batch prefix drift — agent reused naming patterns from another package without re-reading current workspace lock files (see `cursor-ios-batch-pm-prefix-drift-20260706.md`).

## Fix

All seven Plan deliverables + `本包登记信息.json` aligned to:

- `dartCodePrefix`: `erbpv`
- LIB root: `lib/erbpv_prepoo/`
- MVVM opaque folders: `erbpv_ember_pulse`, `erbpv_quill_dock`, `erbpv_pulse_mesh`
- Theme subdirs: `erbpv_grade_erp_atlas/`, `erbpv_streak_erp_pulse/`
- Asset root: `assets/erbpv/bundled/`; skin: `erbpv_skin/`
- namingRuleMeta: `erp` embed + `bv` class suffix (reverse_initials)

## Product mapping (deck × domain)

School-supply checklist domain mapped to PM deck: streaks on daily tick/save; tag bars from supply tags; innovation panels = budget cap/duplicate insights; waterfall = journal receipt heroes; bottom sheet = Quick Compose.

## Gate reminder

Grep deliverables for any 4–6 letter prefix ≠ `erbpv` before Plan gate; `本包登记信息.json` `codeAntiCorrelation.dartCodePrefix` must match `assetBrief` paths.

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/Prepoo/cursor-ios-batch-Prepoo-pm-ui-plan-20260706]]
