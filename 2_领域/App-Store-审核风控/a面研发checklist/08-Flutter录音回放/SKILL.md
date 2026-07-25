---
name: check-flutter-audio-playback
description: >-
  A 面研发 check 第 8 步：检测并修复单个 Flutter 工程录音后无法收听/回放问题。
  覆盖 VideoPlayerController 误播 .m4a、录完无播放 UI、缺 audioplayers、
  空壳 .m4a（28 字节）、temp 文件 copy 录音、audioplayers DarwinAudioError、
  音频路径只存不展示、删除无确认等高频 bug。
  当用户提到「录音无法播放」「录完听不了」「voice memo」「AudioPlayer」
  「DarwinAudioError」「AVPlayerItem.Status.failed」「VideoPlayerController 音频」
  「mic 录完没反应」「Recording failed or too short」时使用。
---

# 08 Flutter 录音回放

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

与 #02 权限运行时配合：麦克风 `request()` 失败会导致录不了；本步管 **录完后的存储、UI 与播放**。

## 现象

| 场景 | 表现 |
|------|------|
| 新建/编辑页录完 | 麦克风图标恢复，但**无播放条/时长**，用户以为没录上 |
| 详情页有「Voice memo attached」 | 点播放无声音，或一直 loading |
| 点播放 | 控件存在但 `.m4a` 播不出（iOS 常见） |
| 终端报错 | `PlatformException(DarwinAudioError, Failed to set source … AVPlayerItem.Status.failed)` |
| UI 假成功 | 显示「Voice memo attached」但**无播放/暂停按钮**（player init 失败仍写了 path） |
| 停录弹窗 | `Recording failed or too short` |

## 根因（高频，多项目复现）

1. **播放器选错 API**：用 `VideoPlayerController` / `video_player` 播纯音频（`.m4a`）。该包面向视频轨，iOS 上对 audio-only 文件常 **initialize 失败或 play 无声**。
2. **录完无 UI**：`record` 停止后只 `setState` 写入 `trAudioPath` / `audioPath`，**compose 页未挂载播放器 Widget**；详情页才有 player（用户录完当场无法试听）。
3. **缺播放依赖**：`pubspec` 有 `record` 无 `audioplayers`（或 `just_audio`），自写 player 却引错包。
4. **路径存绝对路径**（次要）：把 `File.path` 写入 SP/JSON，重装后失效——表现为「以前能播现在不能」，见产品要求 §5.5。
5. **录音产出空壳 `.m4a`（Gloioo 真案例）**：
   - 录到 `temp_voice.m4a`，`stop()` 后再 `File.copy` 到正式路径——易在 finalize 前 copy 或留下无效文件。
   - `const RecordConfig()` 默认 **双声道**，部分设备/场景下录制异常。
   - 停录后**不校验文件大小**，28 字节空壳（仅 `ftyp` 头）仍写入 model → UI 显示已附加但 AVPlayer 播不了。
6. **audioplayers iOS 配置不全**：仅用 `setSourceDeviceFile(path)`、`mimeType: null`，录完 session 未切 playback → `DarwinAudioError`。

## 验证环境（必读）

| 环境 | 录音 | 说明 |
|------|------|------|
| **真机** | ✅ 必测 | 本步修复方案以真机录 3–5 秒 + 当场播放为准（Gloioo 真机验证通过） |
| **iOS 模拟器** | ❌ 不可靠 | **默认无麦克风**；即使用 I/O → Audio Input 配置，也常产出 **28 字节空壳 m4a**，会误报播放失败。**勿在模拟器上判定录音功能失败。** |

排查时若模拟器出现 `DarwinAudioError` + 文件 `ls -la` 仅 **28 B**，先换真机复测，再改代码。

## 硬性规范

| 禁止 | 必须 |
|------|------|
| `VideoPlayerController` 播 `.m4a` / voice memo | `audioplayers` 的 `AudioPlayer` + `DeviceFileSource(..., mimeType: 'audio/mp4')` |
| 录到 temp 再 copy 到正式路径 | **start 时直接写到** `user_media/audio/voice_<ts>.m4a` |
| `const RecordConfig()` 无参默认值 | 显式 `aacLc` + `numChannels: 1` + `sampleRate: 44100` |
| 停录不校验就写 path | 停录后 `lengthSync() >= 512`（或类似阈值），否则删文件 + AlertDialog |
| 只依赖 `permission_handler` | 另调 `AudioRecorder.hasPermission()`；`isRecording()` 确认已开录 |
| init 失败仍显示「Voice memo attached」 | loading / `Could not play recording` + 删除按钮 |
| 绝对路径持久化 | `path_provider` + **相对路径**（如 `user_media/audio/voice_xxx.m4a`） |
| 删除录音无确认 | `AlertDialog`（Cancel / Delete）后再删文件 + 清 model |
| 新增 native 插件后只 hot reload | **`Hot Restart`（R）** 或重装 |
| 仅在模拟器验录音 | **真机**录 → 当场播 → 保存 → 详情再播 |

产品要求对照：`工具包Flutter产品要求.md` §5.4.1（录音指示器）、§5.4.2（回放/暂停/删除）、§5.5（相对路径）。

## 检测

### Step 1: 是否存在录音能力

```bash
rg 'record:|AudioRecorder|trToggleVoice|Permission\.microphone' <项目>/pubspec.yaml <项目>/lib --glob '*.dart'
```

无录音 → **N/A**，跳过本步。

### Step 2: 播放实现是否误用 video_player

```bash
rg -n 'VideoPlayerController|video_player' <项目>/lib --glob '*.dart'
rg -l 'mic|voice|audio|AudioRecorder|\.m4a' <项目>/lib --glob '*.dart' | xargs rg -l 'VideoPlayerController' 2>/dev/null
```

命中「音频相关文件 + VideoPlayerController」→ ❌

### Step 3: 依赖是否匹配

```bash
rg '^  record:' <项目>/pubspec.yaml
rg '^  audioplayers:|^  just_audio:' <项目>/pubspec.yaml
```

有 `record`、lib 内有播放逻辑，但无 `audioplayers` / `just_audio` → ❌

### Step 4: compose 页是否展示播放器

```bash
rg -n 'trAudioPath|audioPath|voicePath|trToggleVoice' <项目>/lib --glob '*compose*.dart' --glob '*edit*.dart' --glob '*form*.dart'
rg -n 'VoiceMemo|AudioPlayer|voice_memo|VoicePlayer' <项目>/lib --glob '*.dart'
```

写入 audio path 的 compose/edit 文件内**无**播放器 Widget 引用 → ❌

### Step 5: 录音/播放反模式（Gloioo 案例）

```bash
rg -n 'temp_voice|File\(.*\)\.copy' <项目>/lib --glob '*.dart'
rg -n 'setSourceDeviceFile|RecordConfig\(\)' <项目>/lib --glob '*.dart'
rg -n 'lengthSync\(\)|_trMinVoice|MinVoice' <项目>/lib --glob '*.dart'
```

| 命中 | 判定 |
|------|------|
| `temp_voice` + `File.copy` 录音 | ❌ 改直写目标路径 |
| `RecordConfig()` 无显式 encoder/numChannels | ⚠️ 建议改 mono AAC |
| 停录逻辑无文件大小校验 | ❌ |
| player 仅 `setSourceDeviceFile` 无 `mimeType` | ⚠️ 补 `DeviceFileSource(..., mimeType: 'audio/mp4')` |

### Step 6: 自动校验（推荐）

```bash
python3 scripts/audit_audio_playback.py <项目>
```

脚本路径：本技能目录 `08-Flutter录音回放/scripts/audit_audio_playback.py`。退出码：`0`=通过，`1`=有问题。

### 判定输出

```
| 类型 | 数量 | 说明 |
|------|------|------|
| VideoPlayer 播音频 | N | 文件:行号 |
| record 无 audioplayers | 0/1 | pubspec |
| compose 缺播放 UI | M | 文件 |
| temp+copy 录音 | K | 文件 |
| 停录无大小校验 | J | 文件 |
```

无问题 → ✅ N/A 或 ✅ 通过。

## 修复

### 1. 添加依赖

```yaml
# pubspec.yaml
record: ^5.1.2
audioplayers: ^6.1.0
```

```bash
cd <项目> && flutter pub get
# 国内镜像：PUB_HOSTED_URL=https://pub.flutter-io.cn FLUTTER_STORAGE_BASE_URL=https://storage.flutter-io.cn flutter pub get
```

### 2. 录音 bridge（media helper 层）

**已验证模式（Gloioo `TrMediaBridgeIu`，真机通过）**：

```dart
static const RecordConfig _trVoiceConfigIu = RecordConfig(
  encoder: AudioEncoder.aacLc,
  bitRate: 128000,
  sampleRate: 44100,
  numChannels: 1,
);
static const int _trMinVoiceBytesIu = 512;
static String? _trPendingVoiceRelIu;

// 开始：permission_handler + hasPermission → 直接 start 到最终绝对路径，记录相对路径
await _trRecorderIu.start(_trVoiceConfigIu, path: trAbsPath);
if (!await _trRecorderIu.isRecording()) throw StateError('Recorder did not start');
_trPendingVoiceRelIu = trRelativePath;

// 停止：await stop() → 校验 size → 不合格删文件 + AlertDialog('Recording failed or too short') → return null
```

要点：
- **不要** `temp_voice.m4a` + `File.copy`
- 失败文案与产品要求一致：`No microphone permission` / `Recording failed or too short`
- async 后弹窗前检查 `context.mounted`

### 3. 播放器（helper 层）

**已验证模式（Gloioo `TrVoiceMemoPlayerIu`，真机通过）**：

```dart
// 播放前校验
if (!file.existsSync() || file.lengthSync() < 512) → 失败 UI

// iOS session
await AudioPlayer.global.setAudioContext(
  AudioContext(
    iOS: AudioContextIOS(
      category: AVAudioSessionCategory.playback,
      options: {AVAudioSessionOptions.mixWithOthers},
    ),
  ),
);

await _player.setReleaseMode(ReleaseMode.stop);
await _player.setSource(DeviceFileSource(path, mimeType: 'audio/mp4'));

// 进度：onPositionChanged / onDurationChanged / onPlayerComplete
// init 失败 → 'Could not play recording' + 删除，勿显示「Voice memo attached」
```

相对路径 → 播放前 `path_provider` + `join(docsDir, relativePath)` 解析为绝对路径。

### 4. compose / edit 页补 UI

在麦克风按钮行下方，当 draft 含 audio path 时挂载与详情页**同一套** player Widget，例如：

```dart
if (_draft.trAudioPath != null) ...[
  TrVoiceMemoPlayerIu(
    trRelativePathIu: _draft.trAudioPath!,
    trOnDeleteIu: () => setState(() => _draft = _draft.copyWith(removeAudio: true)),
  ),
],
```

### 5. 删除流程

```dart
final ok = await showDialog<bool>(...); // Cancel / Delete
if (ok != true) return;
await player.stop();
await resolvedFile.delete();
onDelete?.call();
```

### 6. 验证

```bash
python3 scripts/audit_audio_playback.py <项目>
flutter analyze <项目>/lib
```

**手工复现（必做，真机）**：

1. 新建页 → 录 **3–5 秒** → 停止
2. **当场**出现播放条，点播放听到声音
3. 保存 → 详情页再播
4. 删除确认后条目消失

新增 `audioplayers` 后须 **Hot Restart**，仅 `r` hot reload 不够。

**模拟器**：可测 UI 挂载与权限弹窗；**录音/playback 结论以真机为准**。

## 提交信息

```
fix(media): 修复录音后无法回放

- 录音直写目标路径，停录校验文件大小
- 播放器 audioplayers + DeviceFileSource(mimeType: audio/mp4)
- compose 页录完展示播放/暂停与进度条
- 删除录音前增加确认弹窗
```

## 排查顺序（Agent 速查）

```
用户说「录完听不了」
  ├─ 当前是模拟器？ → 提醒无麦，换真机复测
  ├─ 终端 DarwinAudioError？ → ls 录音文件是否仅 28B 空壳
  ├─ compose 页有没有 player UI？ → 无则先补 UI
  ├─ player 是否 VideoPlayerController？ → 是则换 audioplayers
  ├─ 录音是否 temp+copy？ → 改直写 + 停录 size 校验
  ├─ RecordConfig 是否裸 const？ → 改 aacLc mono
  ├─ setSource 是否缺 mimeType / AudioContext？ → 补齐
  ├─ pubspec 有 record 无 audioplayers？ → 补依赖 + restart
  ├─ 权限 #02：PERMISSION_MICROPHONE + NSMicrophoneUsageDescription
  └─ 持久化是否绝对路径？ → 改相对路径 + trResolveFile
```

## 案例：87-0706 四包 audit audio_playback 残留

| 包 | 现象 | 修复 |
|----|------|------|
| Nailoo | 停录后 playback fail · audit fail | 停录校验 `await file.length()` ≥ 阈值；勿仅 `lengthSync()` 或空 temp 文件 |
| Ordiio | 同上 | 同上 |
| Swaioo | audit 无 audio_playback 项 | — |
| Paiooi | audit 8/8 | — |

**验收**：真机录 3–5s → 当场播放有声音 → 保存后详情再播。

**来源**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-四包横向回归-20260706]] · 语义等价见 [[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-a面审计语义等价-20260629]]

## 附加资源

- 校验脚本：[scripts/audit_audio_playback.py](scripts/audit_audio_playback.py)
- 批次产品要求：`工具包Flutter产品要求.md` §5.4.1–5.4.2、§5.5
- **典型案例（真机验证）**：Gloioo `TrMediaBridgeIu.trToggleVoiceIu` + `TrVoiceMemoPlayerIu` + `TrFiringComposeIu` · **Inkloo** `UyVoiceMemoPlayerPj` + `uyShowVoiceRecorderPj` + `uy_template_fill_view_pj.dart`（2026-07-02 · `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-填表页Modal与录音回放.md`）

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
