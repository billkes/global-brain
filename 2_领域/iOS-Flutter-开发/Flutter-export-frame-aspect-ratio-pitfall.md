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

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
