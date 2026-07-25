# Ordiio ZoneAtlas UI 精修 + Before-After 录音/相册修复

> 日期：2026-07-06  
> 工作区：`output/Ordiio-Flutter/Ordiio/`  
> 批次：`task.csv` 在列（活跃包）

## 会话摘要

1. **ZoneAtlas 首页美化**：新增共享组件 `MaoraEmptyChecklist`（lifted 卡片 + 编号步骤 + 图标）、`MaoraSectionLabel`；Technique 横滑卡增强；Quick actions 改全宽纵向排列；习惯摘要改 lifted 卡。
2. **Start with Kitchen 无效**：原逻辑仅 `maoraActiveZoneId = 'kitchen'`（默认值），界面无变化 → 增加 `maoraAtlasGuideDismissed` 持久化 + 跳转 `MaoraTechniqueBrowserLayer(kitchen)`。
3. **Kitchen 技巧浏览页美化**：区域 Hero 卡、模板序号、`Browse/Remix` 胶囊 CTA、整卡可点。
4. **Before & After Log · 相册**：单一 `Choose from Gallery` 拆为 **Choose Before/After from Gallery**，分别写入 `_maoraBeforePhoto` / `_maoraAfterPhoto`。
5. **Before & After Log · 录音计时**：`_maoraRecordSec` 仅初始化无递增 → `Timer.periodic(1s)` + `dispose` 取消；显示 `分:秒`。

## 改动文件

| 文件 | 变更 |
|------|------|
| `maora_shell/maora_shared_widgets.dart` | `MaoraEmptyChecklist`、`MaoraSectionLabel`；`MaoraPillButton` 加 `MaterialType.button` |
| `maora_spark_slot/.../maora_zone_atlas_tab.dart` | 首页美化；Start CTA → 收引导 + push browser |
| `maora_byte_port/.../maora_handbook_store.dart` | `maoraAtlasGuideDismissed` + `maoraDismissAtlasGuide()` |
| `maora_spark_slot/.../maora_technique_browser_layer.dart` | 浏览页 UI 重构 |
| `maora_spark_slot/.../maora_tip_shelf_tab.dart` | 空态复用 `MaoraEmptyChecklist` |
| `maora_spark_slot/.../maora_before_after_layer.dart` | 相册前后拆分；录音 Timer |

## 踩坑（可复用）

| 现象 | 根因 | 修复 |
|------|------|------|
| 空态 CTA 点了没反应 | 写入状态与 UI 展示条件无关（如 zone 已是默认值） | CTA 须产生**可见反馈**：导航 / dismiss 引导 / SnackBar |
| 录音 UI 显示 0:00 不动 | 只有 `_sec = 0`，无 `Timer.periodic` | 开录启动 Timer，`stop`/`dispose` 取消 |
| Technique 横滑卡 overflow | `Column` + `Spacer` 固定高度不足 | 去 Spacer、缩 thumb/padding 或加 ListView 高度 |

## 验证

```bash
flutter test test/flows/main_tool_flow_test.dart  # pass
```

## 手测清单

- [ ] 首启 ZoneAtlas → Start with Kitchen → 引导卡消失 + 进入 Kitchen 列表
- [ ] Before-After → Choose Before/After from Gallery 各写对应预览
- [ ] Add Voice Reflection → 计时 0:01、0:02… 递增；Stop & Save 后归零

## 关联规范

- `Ordiio/视觉蓝图.md` §4 ZoneAtlas · §5 Browser · §7 Before-After · §Empty State · Shared Component Whitelist
- `Ordiio/功能文档.md` Main Tool Flow step 2–4

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 批次 MOC：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 归档 Phase 1–7：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
