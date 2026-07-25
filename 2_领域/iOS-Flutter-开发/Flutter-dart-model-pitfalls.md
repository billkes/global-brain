# Flutter Dart 数据模型踩坑（跨项目）

> 本地持久化实体、factory 默认值、可变集合等运行时逻辑错误（非 UI layout、非 widget test）。

---

## factory 默认 `const []` 导致 `.add()` 运行时失败

| 项 | 说明 |
|----|------|
| **现象** | Step Shot **Attach failed** / Voice Note **Recording failed**；Prep Note 同路径却正常 |
| **根因** | `GatherEpyEntry`（或同类 ledger 实体）构造函数默认 `screenshotPathepyList = const []`、`voiceNotepyList = const []`；`fromTutorial()` 未显式传可变列表 → `.add()` 抛 `Unsupported operation: Cannot add to an unmodifiable list`；外层 `catch (_) {}` 吞异常只显示泛化 SnackBar |
| **触发条件** | 用户**未先 Save to Gather**，直接从教程详情 Attach Step Shot / 录 Voice — `_resolveGatherEntryepy` 走 `fromTutorial` 新建条目 |
| **为何 Prep Note 正常** | 只赋值 `prepNotepy` 字符串，不 mutate 列表 |
| **修复** | `fromTutorial` / `fromPrompt` 等 factory 对后续会 `.add()` 的字段显式传 **`<T>[]` 或 `List<T>.from(...)`**，勿依赖 `const []` 默认 |
| **自检** | 搜 `= const []` 且字段类型为 `List<` 非 final；搜 `.add(` 目标是否可能来自 factory 默认 |
| **案例** | Braoio `GatherEpyEntry.fromTutorial` + `bepy_step_epy_shot.dart` / `bepy_voice_epy_note.dart`（2026-07-01） |

```dart
// ❌ fromTutorial 省略列表 → 继承 const [] 默认
factory GatherEpyEntry.fromTutorial(TutorialEpyRecord t) => GatherEpyEntry(
  idepy: 'gather_${t.idepy}_…',
  titleepy: t.titleepy,
  // screenshotPathepyList 默认 const [] → Attach 时 .add 崩溃
);

// ✅ 显式可变空列表
factory GatherEpyEntry.fromTutorial(TutorialEpyRecord t) => GatherEpyEntry(
  idepy: 'gather_${t.idepy}_…',
  titleepy: t.titleepy,
  stepPathepyList: List<String>.from(t.stepPathepyList),
  screenshotPathepyList: <String>[],
  voiceNotepyList: <VoiceEpyNote>[],
);
```

**注意**：Dart 命名可选参数默认值**勿**写可变 `[]`（多实例共享同一 list）；factory 内每次 `[]` 是安全的。

---

## Equatable `props` 过窄导致 working draft 更新被 Cubit 吞掉

| 项 | 说明 |
|----|------|
| **现象** | Drill Draft 调滑块/tag 后进入 Session log / Photo / Voice 子页保存，返回 builder 滑块与 tag 恢复默认；附件字段也可能未写入 |
| **根因** | 实体 `props` 仅 `[id, savedAt]`；`faponUpdateDraft` 改 intensity/sessionLog 等时 **Equatable 判等 → Cubit 不 emit**；builder 本地 `setState` 仍显示新值，子页读 stale `faponWorkingDraft`；返回时 sync 用旧 draft 覆盖本地 |
| **修复** | `props` 纳入全部可变字段；子页 push 前 **flush 本地 draft 到 Bloc**；返回后 sync；builder 增加 attachments 摘要区 |
| **自检** | 搜 `extends Equatable` + `props => [` 是否漏业务字段；改 slider 后 `bloc.state.workingDraft` 是否同步 |
| **案例** | Runioy `fapon_merk_drill_record.dart` + `fapon_merk_draft_builder_layer.dart`（2026-07-02） |
| **索引** | `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-导航与Draft状态.md` |

---

## Gather Ledger 书签 Save 重复条目（须 upsert by tutorialId）

| 项 | 说明 |
|----|------|
| **现象** | 同一教程在 Gather Ledger **出现两条**：一条有笔记/图/音，一条只有标题无用户内容；或多次点书签 Save 越积越多 |
| **根因** | 教程详情 **Save to Gather** 每次 `GatherEpyEntry.fromTutorial` + `saveGatherEntryepy(insert)`，**不查** `tutorialIdepy` 是否已存在；而 Prep Note / Step Shot / Voice 用 `_resolveGatherEntryepy` 按 `tutorialId` 更新同一条 |
| **文档意图** | 功能文档步骤 7–10：笔记/截图/语音均写入 **同一条 entry** 的字段（prepNote / screenshots / voiceNotes），非四条独立存档 |
| **修复** | Session 层统一：**`findGatherByTutorialIdepy`** · **`resolveGatherEntryForTutorial`** · **`persistGatherEntryepy`**（同 tutorialId → update + 字段 merge，否则 insert）；书签 Save 与子页 **共用** persist；启动 **`_dedupeGatherLedgerepy`** 合并历史重复 |
| **字段 merge** | `prepNote` 覆盖；`screenshots` / `voiceNotes` **追加**（路径去重）；re-save 书签 **勿**清空已有用户字段 |
| **例外** | Daily Prompt `fromPrompt`（无 tutorialId）仍可走 `saveGatherEntryepy`，允许多条 prompt 记录 |
| **自检** | 搜 `saveGatherEntryepy(GatherEpyEntry.fromTutorial` 是否绕过 upsert；同一 tutorial 连点 Save 后 `gatherEntriepyList.where(tutorialIdepy==…).length == 1` |
| **测试** | `test/flows/gather_upsert_test.dart`：persist 幂等 · resolve 返回已有 · boot dedupe |
| **案例** | Braoio `bepy_session_epy_node.dart` + 四个 prep 入口（2026-07-01 对话批次） |

```dart
// ❌ 书签每次新建
await sessionEpyNode.saveGatherEntryepy(GatherEpyEntry.fromTutorial(tutepy));

// ✅ upsert
final entry = sessionEpyNode.resolveGatherEntryForTutorial(tutepy);
entry.savedAtEpy = DateTime.now();
await sessionEpyNode.persistGatherEntryepy(entry);
```

**UX 补充**：教程 **Diagram Detail** 只展示 bundled 步骤图；用户笔记/图/音在 **Gather Ledger → Saved Recipe Detail** 查看（详情页可优先展示用户内容、步骤图缩略放末尾）。

---

## Demo mock seed ↔ 持久化模型

| 项 | 说明 |
|----|------|
| **现象** | import 后列表重复、Filter 错乱、Compose 缺行 |
| **根因** | mock JSON 未遵守 app upsert/文件名约定 |
| **修复** | Braoio：**一 `tutorialId` → 一 Gather 行**；Inkloo：`manifest copy[].to` = 实际 Documents 文件名；Runioy：字段对齐 drill `fromJson` |
| **案例** | Braoio A面索引 · Inkloo demo_mock · Runioy demo_mock（2026-07-01–02） |

---

## 关联

- Runioy Draft working draft：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-导航与Draft状态.md` §3
- Braoio 修复索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-A面索引.md` §Attach Step Shot Attach failed · §Gather upsert 同教程一条记录
- UI SnackBar 泛化错误文案：`2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md`
- Widget test（本 bug 现有用例仅测页面渲染，未覆盖 attach 写入）：`2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls.md`

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
