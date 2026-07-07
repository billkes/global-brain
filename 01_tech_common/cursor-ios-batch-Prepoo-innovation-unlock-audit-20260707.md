# Prepoo Detail Innovation unlock（audit-extra-7 · 2026-07-07）

## 结论

Entry Detail 两 panel（`cap_overrun` / `duplicate_lines`）锁定态仅 lightbulb + `Unlock insight (free|15 coins)`；`innovation_free_v1` 初始 3，耗尽后 15 coins + `ErbpvDialogerpChromebv.erbpvShowCoinDeducterpDialogbv`；Cancel/余额不足不扣。

## 修复要点

原实现先 `erbpvDeductCoinserpAmountbv(15)` 再持久化 unlock，且未检查 `bool` 返回值，违反产包计划「deduct on success only」与 checklist「fail→no deduct」。

**改序**：Confirm（付费）→ `_erbpvUpdateEntrybv` 写入 `innovationUnlocked` → 成功后再 `erbpvConsumeInnovFreeerpUsebv` / `erbpvDeductCoinserpAmountbv`；deduct 失败则 rollback 移除 panel id。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Prepoo]]
- [[2_领域/iOS-Flutter-开发/cursor-ios-batch-watermark-export-gating-split-20260706]]
