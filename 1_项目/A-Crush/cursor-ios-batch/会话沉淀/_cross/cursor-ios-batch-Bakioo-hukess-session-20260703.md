# Bakioo 对话全量沉淀（hukess-end · 2026-07-03 · 续）

**项目路径**：`cursor-ios-batch/output/Bakioo-Flutter/Bakioo`

---

## 本轮交付总览（续会话 · 第二次 hukess-end）

| 主题 | 状态 | 说明 |
|------|------|------|
| Coin Store 小屏购买按钮溢出 | ✅ | `mainAxisExtent:148` + 紧凑价签；320/375/390 测试通过 |
| Reference Clip 可交互播放器 | ✅ | `KaibuClipKabPlayeriu` 抽取 + 详情/创作页接入 |
| Crumbvault 列表间距 | ✅ | 勾选/滑动/普通行统一 `bottom:10` |
| Git 拆分提交 | ✅ | 4 commits（见 §10） |
| 周末计划导出预览美化 | ✅ | `kaibu_weekend_kab_export.dart` 槽位卡/缩略图/空列占位 |
| 烘焙会话成品照双源 | ✅ | `kaibu_session_kab_log.dart` 拍照 + 相册 bottom sheet |
| Bake Session 详情美化 | ✅ | `kaibu_session_kab_detail.dart` 斜切卡分区 |
| Tab1/Tab2 详情差异化 | ✅ | 工作流详情 vs 库管档案详情；删原合一页 |
| demo_mock 灌数 | ✅ | 4 配方 + 5 占位图；clear + import 模拟器 |
| 验收 | ✅ | `coin_store_test` 3/3 · `main_tool_flow_test` pass |

---

## 1. 周末计划导出预览（`kaibu_weekend_kab_export.dart`）

| 区域 | 改动 |
|------|------|
| 卡头 | 副标题「N bakes scheduled」+ primary 强调线 |
| 列 | SAT/SUN 胶囊 + 竖分隔线 |
| 配方槽 | 斜切条 + cover 缩略图 + FittedBox 标题 + 难度/类型 badge |
| 空列 | 「Open day」占位 |
| 预览页 | 说明文案 · 双层阴影 · free exports warning pill |
| 导出 | `precacheImage` 扩展至配方 `FileImage` |

**铁则**：WYSIWYG 1080×1440 同一棵树；`LayoutBuilder` + `FittedBox(scaleDown)` 槽位精算。

---

## 2. Log Bake Session 成品照（`kaibu_session_kab_log.dart`）

- **现象**：`Add Finished Photo` 硬绑 `ImageSource.camera`
- **修复**：bottom sheet → Take Photo / Choose from Library；`_kabPickPhoto(ImageSource)`；camera/photos 分权限
- **测试**：`Add Finished Photo` → `Choose from Library`

---

## 3. Bake Session 详情（`kaibu_session_kab_detail.dart`）

- 配方名 + 时间 header（halftone）
- NOTES / FINISHED PHOTO / VOICE MEMO / LINE THAT DAY 斜切卡
- 语音播放紫色可点卡 + 删除确认弹窗
- 底部「Baked on」时间 pill

---

## 4. Tab1/Tab2 配方详情拆分

| 入口 | 页面 | 文件 | 重点 |
|------|------|------|------|
| Tab1 Heatshelf | Bake workflow | `kaibu_heatshelf_recipe_kab_detail.dart` | 快捷操作 Log/Prep/Daily Line · 可编辑 Prep · Daily Line · Sessions |
| Tab2 Crumbvault | Vault record | `kaibu_crumbvault_recipe_kab_detail.dart` | Vault Profile · Reference Clip · Library Snapshot · Session History · Archive/Restore |

**路由**：`kabPushHeatshelfRecipeDetail` · `kabPushCrumbvaultRecipeDetail` · `kabPushRecipeDetail` 别名 Heatshelf  
**删除**：`kaibu_recipe_kab_detail.dart`  
**测试**：Prep / Log Session 改点快捷操作文案

---

## 5. demo_mock（`demo_mock/`）

| 项 | 内容 |
|----|------|
| vault | `bakioo_recipes_v1` ← `json/recipes.json`（4 条：3 active + 1 archived） |
| 首条 | Sunday Sourdough · prep + daily line + session 附图 |
| 占位图 | 5 张 ERROR BUILD（4 card + 1 session finish） |
| prefs | welcome · coin 25 · free_remaining 2 · batch_tag_free 2 |
| bundleId | `test.duckegg.ios` |

**已执行**（iPhone 16 Plus 1 · `78E6A252-8692-423B-BFCC-FA9237C779CE`）：

```bash
cd demo_mock && python3 generate_media.py
python3 import_demo.py clear --udid 78E6A252-8692-423B-BFCC-FA9237C779CE
python3 import_demo.py import --udid 78E6A252-8692-423B-BFCC-FA9237C779CE
# Simulator 图标冷启动
```

验收：4 recipes · 5 PNG · 5 `flutter.*` prefs 键。

---

## 6. 关键文件（续）

| 区域 | 文件 |
|------|------|
| 导出预览 | `kaibu_weekend_kab_export.dart` |
| 会话 Log | `kaibu_session_kab_log.dart` |
| 会话详情 | `kaibu_session_kab_detail.dart` |
| Heatshelf 详情 | `kaibu_heatshelf_recipe_kab_detail.dart` |
| Crumbvault 详情 | `kaibu_crumbvault_recipe_kab_detail.dart` |
| 路由 | `kaibu_app_kab_router.dart` |
| demo_mock | `demo_mock/manifest.json` · `json/recipes.json` |
| 测试 | `test/flows/main_tool_flow_test.dart` |

---

## 7. 子文档索引（续）

| 文件 | 主题 |
|------|------|
| `cursor-ios-batch-Bakioo-export-preview-polish-20260703.md` | 导出预览美化 |
| `cursor-ios-batch-Bakioo-session-photo-picker-20260703.md` | 成品照双源 |
| `cursor-ios-batch-Bakioo-tab-detail-split-20260703.md` | Tab 详情拆分 |
| `cursor-ios-batch-Bakioo-demo-mock-20260703.md` | demo_mock 灌数 |

---

## 8. 复用要点（跨项目）

- **导出卡槽位**：thumbH 固定比例 + `FittedBox(scaleDown)` 全文案（见 `Flutter-widget-rasterize-export.md`）
- **双源选图**：Treloo 范式 `showModalBottomSheet<ImageSource>` + 分权限
- **Tab 差异化详情**：同 Entity 不同入口 widget 结构，勿同一 Column 换色
- **demo_mock**：`bakioo_recipes_v1` prefs JSON 串；列表 3–5 条；import 后图标冷启动

---

## 9. Reference Clip 视频播放（2026-07-03）

| 项 | 结论 |
|----|------|
| **现象** | Crumbvault 详情 clip 只显示首帧；Compose 仅文件名条 |
| **修复** | 抽 `KaibuClipKabPlayeriu`（play/pause · seek · 时长）于 `kaibu_shared_kab_widgets.dart` |
| **接入** | `kaibu_crumbvault_recipe_kab_detail.dart` · `kaibu_recipe_kab_compose.dart` 用 `FutureBuilder` + 播放器 |
| **详情** | `cursor-ios-batch-Bakioo-video-clip-player-20260703.md` |

---

## 10. Coin Store 小屏购买按钮溢出（2026-07-03 · 本会话主任务）

| 项 | 结论 |
|----|------|
| **现象** | 320pt 下 Regular 网格 `Column` 纵向溢出 ~27px；价签/按钮被裁切 |
| **根因** | `childAspectRatio:1.18` 格高不足；`KaibuSlantKabCardiu` 左条 14px + padding 压缩内容区至 ~96px |
| **修复** | `mainAxisExtent:148`；单行 `N coins` + `Spacer` + `kabCompact` Buy pill；Promo 卡同步 |
| **测试** | `kaibuPumpCoinStoreLayer` · `kaibuExpectNoLayoutOverflow`；`coin_store_test.dart` 320/375/390 |
| **验收** | `flutter test test/flows/coin_store_test.dart` → **3 passed** |
| **详情** | `cursor-ios-batch-Bakioo-coin-store-small-screen-20260703.md` · `Flutter-ui-layout-pitfalls.md` §mainAxisExtent |

---

## 11. Crumbvault 列表间距（2026-07-03）

- 列表 `itemBuilder` 重构：`late kabTile` 分支（勾选 / active Dismissible / archived Dismissible / 默认）
- 统一 `Padding(bottom: 10)` 外包，消除行间贴紧

---

## 12. Git 提交（hukess-commit · 4 次）

| SHA | 说明 |
|-----|------|
| `030dd71` | feat(ui): 抽取 KaibuClipKabPlayeriu 共享参考视频播放器 |
| `af11134` | feat(ui): 食谱详情与创作页接入可交互参考视频预览 |
| `b512b0c` | fix(ui): Crumbvault 列表条目增加统一底部间距 |
| `a165aa2` | fix(iap): 修复 Coin Store 小屏购买按钮布局溢出并补窄屏测试 |

分支 `master` 领先 `origin/master` 23 commits（截至本会话末）。

---

## 13. 关键文件（本会话新增/变更）

| 区域 | 文件 |
|------|------|
| 内购页 | `kaibu_coin_kab_store.dart` |
| 视频播放器 | `kaibu_shared_kab_widgets.dart` `KaibuClipKabPlayeriu` |
| Crumbvault 详情 | `kaibu_crumbvault_recipe_kab_detail.dart` |
| 食谱创作 | `kaibu_recipe_kab_compose.dart` |
| Crumbvault 列表 | `kaibu_crumbvault_kab_hub.dart` |
| 测试 harness | `test/helpers/kaibu_test_harness.dart` |
| 内购测试 | `test/flows/coin_store_test.dart` |

---

## 14. 子文档索引（完整）

| 文件 | 主题 |
|------|------|
| `cursor-ios-batch-Bakioo-coin-store-small-screen-20260703.md` | 小屏购买按钮溢出 |
| `cursor-ios-batch-Bakioo-video-clip-player-20260703.md` | Reference Clip 播放器 |
| `cursor-ios-batch-Bakioo-export-preview-polish-20260703.md` | 导出预览美化 |
| `cursor-ios-batch-Bakioo-session-photo-picker-20260703.md` | 成品照双源 |
| `cursor-ios-batch-Bakioo-tab-detail-split-20260703.md` | Tab 详情拆分 |
| `cursor-ios-batch-Bakioo-demo-mock-20260703.md` | demo_mock 灌数 |
| `cursor-ios-batch-Bakioo-coin-store-polish-20260703.md` | 内购页美化（前轮） |

---

## 15. 复用要点（跨项目 · 本会话）

- **IAP 小屏格卡溢出**：弃 `childAspectRatio` 改 **`mainAxisExtent`**；卡内 **`Spacer` + compact CTA**；test 直 pump Layer + `takeException() isNull`
- **参考视频**：抽共享 `StatefulWidget`（listener + dispose + seek）；详情/表单用 `FutureBuilder<File?>` 解析路径
- **列表 tile 多分支**：`late final tile` 统一外包间距，避免各 `return` 重复 padding

---

## 触发链（完整）

导出预览 → 成品照相册 → Session 详情 → Tab 详情拆分 → demo_mock → Reference Clip 播放器 → **Coin Store 小屏溢出修复 + 测试** → hukess-commit(4) → **hukess-end**

---

## 16. 续轮 · Tab2 列表间距（2026-07-03 · hukess-start/end）

| 项 | 结论 |
|----|------|
| **用户反馈** | Tab2（Crumbvault）列表无垂直间距 |
| **对照** | Tab1 Heatshelf 已有 `Padding(bottom: 10)` |
| **修复** | `kaibu_crumbvault_kab_hub.dart`：`late kabTile` 分支后统一 `Padding(bottom: 10)` |
| **沉淀** | `Flutter-ui-layout-pitfalls.md` §PageView 多 Tab 列表行距不一致 · `tab-polish-20260703.md` 补 Crumbvault 行 |
| **未做** | hukess-start 内购页 audit（本轮仅列表间距） |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-_cross]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
