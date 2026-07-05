# cursor-ios-batch Pipeline V2（2026-07-03）

## 变更

- **run 四角色**：PM → UI → Programmer → Tester（task 准备仍在 `batch task`）
- **删除 blocking**：Phase 5 自审、Phase 6 a-side 6 项、Phase 8/9/10
- **Programmer**：脚本 prep（flutter create + 配图）+ Agent 一次实现 + `pub get/analyze` gate
- **Tester**：Main Tool Flow，默认最多 3 轮打回 Programmer
- **状态键**：`phase_pm` / `phase_ui` / `phase_programmer` / `phase_tester`；旧 `phase1`…`phase7` 可读续跑

## 陷阱

- A-side 规则写入 `phase_programmer.txt`，不再脚本硬杀（如 dialog_textfield）
- ~~旧断点仅重跑 analyze gate~~ → **已改**：analyze 失败打回 `phase_programmer_analyze_fix` Agent（见 `cursor-ios-batch-programmer-analyze-fix-20260703.md`）
- 删仓库重跑前须清 `contentpack-registry.json` 对应条，否则 PM `themeAngle too similar` 自撞

## 成功标准

- ✅ = Tester done
- ⚠️ = Programmer done 但测试未完成

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
