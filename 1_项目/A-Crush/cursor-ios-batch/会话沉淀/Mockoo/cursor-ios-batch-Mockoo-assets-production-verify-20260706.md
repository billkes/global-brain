# Mockoo production assets 复验（audit-12 已落地）

> 日期：2026-07-06 · 包：Mockoo · phase：Assets production

## 结论

- lib-first 6 条 = 磁盘 6 张 = `image_prompts.json` live 6；`audit_assets.py` / `audit_placeholders.py` 均 exit 0
- 目视非条纹占位：export frame · grain tile · splash band · welcome hero · empty teaser · watermark stamp 均为 peach/plum 主题真图（672KB–1.86MB，MD5 各异）
- 无 UNUSED 可删（tab_scene×3 已在上轮对齐时移除）

## 陷阱

- `image_prompts.md` 仍写 live 8 + `assets/sofrp/*` 旧路径；**以 `SofrpAssetLane` + `image_prompts.json` 为准**，勿向 sofrp 路径补图
- Production phase 若 audit-12 GenerateImage 已完成，可复验后直接通过，不必重复生成

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-placeholders-gen-20260706]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-assets-align-20260706]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Mockoo]]
