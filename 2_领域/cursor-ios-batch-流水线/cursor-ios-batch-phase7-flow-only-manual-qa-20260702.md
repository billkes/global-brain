# Phase 7 flow-only + 手动测试规范（2026-07-02）

## 策略
- **产包自动化**：Phase 7 只写/跑 `test/flows/main_tool_flow_test.dart`；Pipeline `flutter test test/flows/`。
- **屏级回归**：不自动化；写入 `cursor-ios-batch/docs/Flutter手动测试规范.md`，上架前**可选**人工勾选。
- **生成期防呆**：PM（Layout Risk）、Designer（375pt behavior）、Phase 4 §8、Phase 5 窄屏扫描。

## 路径
- 手动规范：`A-Crush/cursor-ios-batch/docs/Flutter手动测试规范.md`
- Prompt：`prompts/flutter/phase7_tester.txt`（flow-only）
- 配置：`FLUTTER_TEST_PATHS=test/flows`

## Inkloo 续跑
若 `test/pages/`、`test/a_side/` 仍存在，Pipeline 默认**不会**跑它们；可手动删除以免 Agent 误改。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
