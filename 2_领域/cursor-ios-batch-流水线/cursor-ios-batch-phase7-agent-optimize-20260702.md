# cursor-ios-batch Phase 7 Agent 优化（2026-07-02）

## 问题
Phase 7 总耗时 ~50min，但 `flutter test` 仅 ~20s。卡点在于 **Cursor Agent 写测试**（含云端重连后长时间无 stdout）。

## 改动
1. **职责拆分**：Agent 只写 `test/`；Pipeline 统一跑 `flutter test` 并从 log 生成 `test/tester-report.md`。
2. **Prompt 收窄**：P0 三尺寸 + 其余屏单尺寸 smoke；禁止 Agent 跑 test、禁止 `pumpAndSettle` 无界等待。
3. **Agent 超时**：`agent_idle_timeout_sec=900`（15min 无输出杀进程）、`agent_phase_timeout_sec=1800`；可外层重试。
4. **flutter test 超时**：`--timeout 30s`、整批 600s wall-clock。
5. **断点续跑**：已有 `test/pages/` 时 Prompt 注入 RESUME，只修失败项。

## 配置（config.yaml / env）
- `CURSOR_AGENT_IDLE_TIMEOUT_SEC`
- `CURSOR_AGENT_PHASE_TIMEOUT_SEC`
- `FLUTTER_TEST_TIMEOUT_SEC`

## 续跑 Inkloo
`./run.sh` → 2 → Inkloo；Phase 7 会重试，Agent 应更快（不跑 test、有 resume 提示）。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
