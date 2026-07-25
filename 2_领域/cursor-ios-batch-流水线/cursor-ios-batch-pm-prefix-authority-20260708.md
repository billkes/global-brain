# PM Plan deliverables — prefix authority pitfall (Naiioo)

## Symptom

PM Phase 1 docs shipped `swnaf_*` vault paths, `SwnafKit`, and `batchDomain2: sw` while `本包代码组合.json` / `本包维度锁.json` lock `dartCodePrefix=zsnar`, `batchDomain2=zs`, `bundleVaultDir=assets/zsnar_vault/`.

## Root cause

Agent copied sibling-pack naming or an older template instead of re-reading dimension lock after batch scaffold.

## Fix

Before writing Plan deliverables, treat **本包维度锁.json** as authoritative for:

- `dartCodePrefix`, `namingRuleMeta.batchDomain2`
- `bundleEntryPath`, `bundleVaultDir`, `assetRoots`
- VIPER `architectureFolders` basenames

Sweep all seven PM files for stale prefix strings (`swnaf`, `sw_raster`) before Plan gate.

## Pass criteria

`本包登记信息.json` → `codeAntiCorrelation.dartCodePrefix` matches dimension lock; H5 kit namespace resolves to `{Prefix}Kit` from that prefix; no `swnaf`/`sw_` asset paths in 功能文档 / 视觉蓝图 / 资源计划.

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-naiioo-pm-deck-theme-reconcile-20260708]]
