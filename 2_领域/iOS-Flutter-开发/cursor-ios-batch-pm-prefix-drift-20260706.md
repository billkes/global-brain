# cursor-ios-batch PM prefix drift guard (2026-07-06)

## Finding

Mockoo Plan phase deliverables initially referenced `ytayi` (another batch package prefix) in Technical Notes, asset paths, 产包计划 VIPER folder names, and 本包视觉锁 — while `本包代码组合.json` / `主题代码布局.txt` authoritative value is **`sofrp`**.

## Root cause

Agent reused folder/asset patterns from a prior package in the same session batch without re-reading `dartCodePrefix` from the current workspace lock files.

## Fix applied

All seven Plan deliverables + `本包资源布局.json` aligned to:

- `dartCodePrefix`: `sofrp`
- LIB root: `lib/sofrp_mockoo/`
- VIPER opaque folders: `sofrp_sage_wave`, `sofrp_ring_zone`, `sofrp_spark_slot`, `sofrp_sage_dock`, `sofrp_dock_path`
- Asset roots: `assets/sofrp/panels/`, `assets/sofrp/icons/`
- Theme subdirs: `sofrp_0_lane_trace/`, `sofrp_1_journal_leaf/` (hash_domain)

## Gate rule for future PM runs

Before writing any path in 功能文档 / 视觉蓝图 / 产包计划 / 视觉锁:

1. Read `本包代码组合.json` → `dartCodePrefix` + `architectureFolders`
2. Read `主题代码布局.txt` → `LIB_ROOT_FOLDER`
3. Grep deliverable draft for any other 4–6 letter prefix — must be zero hits except exemptions (architecture role basenames from lock)

Plan gate should fail if `本包登记信息.json` `codeAntiCorrelation.dartCodePrefix` ≠ paths in assetBrief.

## Mockoo product notes (no new architecture)

- Single-stack header segments (no BottomNavigationBar) per designer deck; PM tab names map to segment pills.
- Export gate: free tier on save success only; premium watermark styles separate 10-coin unlock per styleId.
- Signature watermark in WYSIWYG export builder layer 5 — not post-Gal overlay.

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/Mockoo/cursor-ios-batch-Mockoo-pm-ui-plan-20260706]]
