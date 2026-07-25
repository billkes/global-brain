# cursor-ios-batch · 四包横向回归（2026-07-06）

> 手工对齐批次收尾验证；gate 脚本对照 `pipeline_gates.py` + `a_side/run_audit_signals.py`，未跑 `./run.sh`。

## 文档 Gate

| 包 | V2 designer | PM+UI+Plan | 备注 |
|----|-------------|------------|------|
| Paiooi | ✅ 0 | ✅ 0 | 已有 Data Contract |
| Nailoo | ✅ 0 | ⚠️ 1 | 缺 Data Contract |
| Ordiio | ✅ 0 | ⚠️ 1 | 缺 Data Contract |
| Swaioo | ✅ 0 | ✅ 0 | 已补 Data Contract + Boundary + Routing |

## 代码 / 测试

| 包 | analyze | 自动化测试 | 备注 |
|----|---------|------------|------|
| Paiooi | ✅ 0 errors | `widget_test.dart` ⚠️ 1 fail | 无 `test/flows/`；splash 断言待核 |
| Nailoo | ✅ 0 errors | `main_tool_flow_test.dart` ✅ | 需先 `pub get` |
| Ordiio | ✅ 0 errors | `main_tool_flow_test.dart` ✅ | |
| Swaioo | ✅ 0 errors | `main_tool_flow_test.dart` ✅ ~4s | |

## Audit signals（脚本 hint，非 Agent 终审）

| 包 | 通过 | 失败项 |
|----|------|--------|
| Paiooi | 8/8 | — |
| Nailoo | 4/8 | permission_runtime, shell_background, audio_playback, assets |
| Ordiio | 5/8 | permission_runtime, audio_playback, assets |
| Swaioo | 5/8 | permission_runtime, shell_background, assets |

### 共性残留

1. **permission_runtime** — Podfile 缺 `PERMISSION_CAMERA/MICROPHONE/PHOTOS` 宏（三包 Nailoo/Ordiio/Swaioo）
2. **shell_background** — Tab shell 未包 GlobalBackground（Nailoo `nauji_tab_uj_shell.dart`、Swaioo `swuva_tab_uv_shell.dart`）
3. **assets** — 磁盘有未引用 PNG（placeholder / empty_state / grain 等）
4. **audio_playback** — 录音停止流缺 file length 校验（Nailoo、Ordiio）

### 包特有

- **Ordiio** — Phase6 placeholder 资产 6/14 未引用（上架前替换）
- **Paiooi** — 无法律/权限 audit 失败；文档 gate 全绿

## 结论

- **文档对齐目标达成**：四包 V2 视觉蓝图 + 视觉锁 + 三件套 ✅；Swaioo PM+UI+Plan 全绿。
- **Flow 测试**：三包有 main_tool_flow；Paiooi 仅 widget_test。
- **代码层**：analyze 四包 0 errors；audit 脚本项需上架前逐项修（Podfile 宏、Tab GlobalBackground、unused assets）。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-四包B面批次]]
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包人工对齐-20260706]]
- 规范：[[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-视觉蓝图深度模板-v2]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
