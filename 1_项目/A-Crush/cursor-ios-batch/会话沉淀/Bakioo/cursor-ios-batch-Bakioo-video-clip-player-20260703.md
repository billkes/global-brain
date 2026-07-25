# Bakioo Reference Clip 视频播放修复（hukess-end · 2026-07-03）

**项目路径**：`cursor-ios-batch/output/Bakioo-Flutter/Bakioo`

---

## 现象

表单页（New/Edit Recipe）MEDIA 区选择 Reference Clip（`.mp4`）后，Crumbvault 详情页 REFERENCE CLIP 区点「Play reference clip」只显示**第一帧**，无法连续播放。

---

## 根因

`kaibu_crumbvault_recipe_kab_detail.dart` 中：

1. `VideoPlayerController.initialize()` 后**未调用 `play()`**，画面停在首帧。
2. **未 `addListener` + `setState`**，播放进度不刷新。
3. 仅有裸 `VideoPlayer` widget，**无播放/暂停与进度条**控件。

---

## 修复

| 文件 | 改动 |
|------|------|
| `kaibu_shared_kab_widgets.dart` | 新增 `KaibuClipKabPlayeriu`：init 后 listener 刷新；play/pause；Slider seek；当前/总时长 |
| `kaibu_crumbvault_recipe_kab_detail.dart` | 移除本地 `VideoPlayerController`；有 clip 时 `FutureBuilder` + `KaibuClipKabPlayeriu` 直接挂载 |
| `kaibu_recipe_kab_compose.dart` | clip 预览由文件名 pill 改为同款播放器，填表页可当场试播 |

**依赖**：`pubspec.yaml` 已有 `video_player: ^2.9.2`（仅视频，勿用于 `.m4a` 语音）。

---

## 复用要点（跨项目）

- `VideoPlayerController.file` 初始化 ≠ 自动播放；需显式 `play()`。
- 进度 UI 必须 `controller.addListener(() => setState())` 或在 `VideoProgressIndicator` 外包 listener。
- 视频与音频分离：`video_player` 播 `.mp4`；`audioplayers` 播 voice memo（见 `08-Flutter录音回放/SKILL.md`）。
- 详情页媒体播放器宜抽 shared widget，compose + detail 共用。

---

## Git

- `030dd71` feat(ui): 抽取 KaibuClipKabPlayeriu
- `af11134` feat(ui): 详情与创作页接入

---

## 触发链

表单选 clip → Crumbvault 详情首帧卡住 → 抽 `KaibuClipKabPlayeriu` → compose 预览同步 → `/hukess-end`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
