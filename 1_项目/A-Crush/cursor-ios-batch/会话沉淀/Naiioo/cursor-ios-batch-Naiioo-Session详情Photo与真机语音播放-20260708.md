# Naiioo — Session 详情 Photo 不显示 · 真机语音播放无声（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · 路由 `#/ledger/new` / `#/ledger/:sessionId`

## 背景

用户反馈两项真机问题：

1. New Session 选图后，详情页「Nail photos」不显示
2. 录音完成后点 Play 无声音，且无成功/失败反馈

## 1. 详情页 Photo 不显示

### 现象

- New Session 选图预览正常（`sessionDraft.photoPath` 有值）
- Create Session 后详情页 `sessionDetailPhotosSection` 显示空态

### 根因

`submitCreateSession` → `doCreate()` 写死 `photoPaths: []`，未纳入 `sessionDraft.photoPath`。

详情页读取 `s.photoPaths`（数组），与草稿字段 `photoPath`（单值）不一致。

### 修复

```javascript
photoPaths: sessionDraft.photoPath ? [sessionDraft.photoPath] : [],
```

**文件**：`assets/zsnar_vault/zsnar_panels/zsnar_core.js`（`zsnar_render.js` 同步）

**注意**：修复前已创建的 session 本地数据无 path，需重新建 session 或重选图。

## 2. 真机语音播放无声

### 现象

- 录完显示「Recorded Ns」+ Play 按钮
- 点 Play 无声音；此前无 toast 区分成功/失败

### 根因

| 层 | 问题 |
|----|------|
| H5 | `playVoiceMemo` 优先 HTML5 `Audio` + `mediaUrl`（localhost mediaServe）；iOS WKWebView 可能 `play()` resolve 但无声，且不 fallback Bridge |
| H5 | `bridgeCall('playAudio').catch(function(){})` 吞错误 |
| Flutter | 录音后 AVAudioSession 仍为 record 语境；`playback` category 播放失败 |
| Flutter | `DeviceFileSource` 缺 `mimeType: 'audio/mp4'` |
| Flutter | 停录未校验文件大小（模拟器易产出 28B 空壳 m4a） |

### 修复

**H5（`zsnar_core.js`）**

- 有 `ZsnarBridge` 时 **直接** `playAudio`，不走 HTML5 Audio
- Play 时 snack「Playing voice memo…」
- 按 `err.code` 区分：`NOT_FOUND` / `FAILED_PRECONDITION` / 通用失败
- `stopVoice` catch 提示录音过短

**Flutter（`zsnar_nova_unit_anchor.dart`）**

- `_assertzsVoiceFileReady`：≥512 字节，否则删文件 + `FAILED_PRECONDITION`
- `_configurezsPlaybackSession`：`playAndRecord` + `defaultToSpeaker` + `allowBluetooth`
- `DeviceFileSource(path, mimeType: 'audio/mp4')` + `setReleaseMode(ReleaseMode.stop)`
- 播放前若仍在录则 `stop()` 释放 session

### 验证（须真机 + Hot Restart）

1. `#/ledger/new` 选图 → Create → 详情页 Nail photos 可见
2. Record 3–5 秒 → Stop → Play 有 snack 且扬声器出声
3. 极短录音 →「Recording too short…」

## 关联待办（前序会话）

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Ledger数据模型-NewSession与语音播放-20260708]] 待办 `photoPaths` → **本稿已闭合**

## 改动文件

| 文件 | 改动 |
|------|------|
| `zsnar_core.js` | photoPaths 写入；playVoiceMemo / stopVoice 反馈 |
| `zsnar_render.js` | photoPaths 同步（非 entry 加载，备档） |
| `zsnar_nova_unit_anchor.dart` | 语音校验 + iOS session + mimeType |

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
