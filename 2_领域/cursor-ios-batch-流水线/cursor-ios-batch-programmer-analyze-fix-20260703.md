# cursor-ios-batch Programmer analyze 失败打回

## 問題
`phase_programmer_agent=done` 但 `flutter analyze` 失敗時，續跑只重跑 analyze gate，不調 Agent，錯誤無法自動修復。

## 解法（Pipeline V2）
- Programmer 階段：analyze gate 失敗後打回 `phase_programmer_analyze_fix` Agent，最多 `max_test_fix_rounds`（預設 3）輪。
- 續跑：`agent done` + `programmer failed` 進入修復循環，不再「僅重跑 gate」。
- Prompt：`prompts/flutter/phase_programmer_analyze_fix.txt`；讀取 `analyze.log` / `phase_programmer_failure_details`。

## 操作
Swaioo 等 `phase_programmer=failed` 任務直接 `batch run` 續跑即可觸發 analyze 修復 Agent。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
