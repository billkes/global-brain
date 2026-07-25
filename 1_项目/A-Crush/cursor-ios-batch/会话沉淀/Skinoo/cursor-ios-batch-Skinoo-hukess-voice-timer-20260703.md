# Skinoo hukess 会话 — Voice reflection 录制计时器（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 触发链

`/hukess-start` 用户截图 Glowplan **Voice reflection** 弹窗 → 录制时计时始终 **00:00** → 修复 → 待 `/hukess-end`

---

## 现象与根因

**现象**：点红色麦克风开始录制后，标题可变为 `Recording…`，但中间计时文本一直显示 `00:00`。

**根因**：`_IkbsyVoiceRecorderSheetbyState` 有 `_iksElapsedMe` 状态并在 `start` 时置零，但**从未启动 `Timer.periodic` 或监听 record 包进度**——UI 只读初始值，录制期间不 `setState` 递增。

---

## 修复

**文件**：`ikbsy_modals_iks_sheets_kp.dart`

| 改动 | 说明 |
|------|------|
| `Timer? _iksElapsedTimerKp` | 录制 tick |
| `_iksStartElapsedTimerMe` / `_iksStopElapsedTimerMe` | 每秒 `setState` +1s；停录 / dispose 时 cancel |
| `_iksFormatElapsedMe` | `MM:SS` 显示（原 `00:${inSeconds}` 仅秒且永不更新） |

停录分支在 `stop()` 前先 `_iksStopElapsedTimerMe()`，避免 sheet 关闭后仍 tick。

---

## 验收

| 检查项 | 结果 |
|--------|------|
| `flutter test` | 7 pass |
| 真机录 3–5s 计时递增 | ⏳ 待用户 Hot Restart 后验 |

**注意**：iOS 模拟器麦克风不可靠（check #08）；计时 UI 可在模拟器验，录音本身以真机为准。

---

## 关联

| 文件 | 主题 |
|------|------|
| `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-permission-audit-20260703.md` | 同 sheet 麦克风权限 |
| `2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md` | 录音/回放规范 |

---

## 复用要点

录音 UI 若有 `Duration _elapsed` 展示，**必须**配 `Timer.periodic`（或 record 包 amplitude/state 流）并在 `stop` + `dispose` 取消；仅有初始 `Duration.zero` 是常见漏项。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
