# Fanioo Look Detail 詳情頁美化 + 圖片自適應（2026-07-03）

**Package:** Fanioo-Flutter · **Prefix:** `rtfam`

## 現象
Look Detail 頁（`rtfam_look_detail_layer.dart`）兩張媒體圖在固定高度容器（200/160）內 `BoxFit.contain`，1024 方圖兩側留白；整體排版平鋪、層級弱。

## 修復

### 1. `rtfamSoftPhotoPreview`（`rtfam_shared_widgets.dart`）
- **`rtfamHeight == null`**：圖片 `width: double.infinity` + **`BoxFit.fitWidth`**，高度隨比例自適應（ListView 內安全）
- **`rtfamHeight != null`**：保留固定框 + `contain`（Lane Tone Studio 預覽區仍用 320）
- 空態：無高度時預設 **140** 最小占位

### 2. Look Detail 美化（`rtfam_look_detail_layer.dart`）
- Hero 卡：泳道 pill + 團名 + occasion，左 gold 豎條
- 分節：STYLING NOTES / MEDIA / DETAILS / VOICE NOTE / ACTIONS（4×20 gold bar）
- 媒體：Idol / Closet 標籤 + **不傳 rtfamHeight** → 全寬自適應
- 元數據、語音、導出狀態：`_RtfamDetailCard` 左 accent + 漸變 slab

## 驗收
```bash
cd Fanioo && dart analyze lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_look_detail_layer.dart lib/rtfam_fanioo/rtfam_skin/rtfam_shared_widgets.dart
```

## 關聯
- `cursor-ios-batch-Fanioo-iap-compose-ui-polish-20260703.md`（同批次 slab/section 語言）
- `Flutter-ui-layout-pitfalls.md` §Braoio Saved Recipe Detail 用户内容优先（全寬大圖）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
