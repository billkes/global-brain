# Bakioo 烘焙会话成品照双源选图（2026-07-03）

**文件**：`kaibu_session_kab_log.dart`

## 现象
「Add Finished Photo」硬绑 `ImageSource.camera`，无法从相册选图。

## 修复
- 点按钮 → `showModalBottomSheet`：`Take Photo` / `Choose from Library`
- 共用 `_kabPickPhoto(ImageSource)`；camera 走 `Permission.camera`，gallery 走 `Permission.photos`（含 limited）
- 副标题改为「Camera or library photo of your bake」
- 测试：`Add Finished Photo` → `Choose from Library`

## 复用
Treloo 双源选图范式（`Flutter-ui-layout-pitfalls.md` §Detail 页 Reference / Mirror）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
