# Wardio — Weekly Pulse 导出 frame 比例修复

**Date:** 2026-07-03

## 根因

- `export_wrd_weekly_pulse_frame.png` 实际 **1024×1024 正方形**，`image_prompts.json` 要求 **1080×1440（3:4）**
- `WrduiWeeklyuiCardWidget` 用 `AspectRatio(3/4)` + `BoxFit.fill` 拉伸 square frame → 头带变窄柱、两侧白边、KPI/sparkline 错位

## 修复

| 项 | 变更 |
|----|------|
| 资源 | 重生成 `export_wrd_weekly_pulse_frame.png` 为 **1080×1440**，全宽头带 24% + cream 正文 + taupe 底栏 13% |
| 脚本 | `Wardio/scripts/render_weekly_pulse_frame.py`；`render_image_prompts_local.py` 增加 `export_wrd_weekly_pulse_frame` 专用绘制 |
| 代码 | Weekly 卡 overlay padding 改为按宽/高比例（4% / 1.8%） |

## 铁则

- 导出 frame **必须与 WYSIWYG 卡同 aspect ratio**（3:4）；禁止 square PNG + portrait `BoxFit.fill`
- `recommendedSize` 与 PIL 输出尺寸一致，phase9 gate 可 sips 校验

## 关联

- `export_wrd_capsule_card_frame.png` 已同理重生成 **1080×1440**（`scripts/render_capsule_card_frame.py`）

## AI frame 白底画板（Ordiio 2026-07-06）

| 现象 | 1024×1024 AI 导出 frame 带外围方形白底 + 内层波浪/content mask，`BoxFit.fill` 进 3:4 卡后出现「画板」 |
| 修复 | 程序化 **1080×1440** 全出血圆角卡（`render_ordiio_export_frame.py`）；Stack 首层 cream canvas；frame 仅装饰顶栏/底栏，**勿烘焙内容区白框** |
| 案例 | Ordiio `maora_export_frame_ora.png` · [[1_项目/A-Crush/cursor-ios-batch/_sessions/Ordiio/cursor-ios-batch-Ordiio-ui-export-room-20260706]] |

## 方形帧 + 非 1:1 预览出现黑色直角画板（Paiooi 2026-07-06）

| 项 | 说明 |
|----|------|
| **现象** | `piaii_ii_export_frame_glyphs.png` 1024²，圆角发光框外四角为不透明黑；`SizedBox(320×400)` + `BoxFit.fill` 拉伸后预览呈「方黑底 + 内圆角卡」 |
| **根因** | 帧 PNG 画布正方形且外区非透明；预览 aspect 4:5 与资产 1:1 不一致且未裁剪 |
| **修复** | ① `AspectRatio(4/5)` 对齐视觉蓝图；② `ClipRRect(borderRadius ≈ 14% 卡宽)` 裁掉四角黑边；③ Stack 首层 `piaiiDarkCardiiFallback` 垫底；④ 内容 inset 用 PIL 量 glow 边框后转比例（~10% 左右 / 12% 底） |
| **文字** | 深色帧 overlay **禁止** `Theme.onSurface`；专用 `piaiiDarkCardiiInk/Muted/Accent` |
| **案例** | Paiooi `piaii_export_countdown_layer.dart` · [[1_项目/A-Crush/cursor-ios-batch/_sessions/Paiooi/cursor-ios-batch-Paiooi-export-contrast-ui-20260706]] |

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
