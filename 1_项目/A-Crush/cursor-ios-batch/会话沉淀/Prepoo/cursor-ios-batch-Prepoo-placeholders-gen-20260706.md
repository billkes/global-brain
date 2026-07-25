# Prepoo audit-12 placeholders GenerateImage

> 日期：2026-07-06 · 包：Prepoo · check：audit-12

## 症状

- audit-11 后 lib 仅 4 live PNG，但 **4 张全为 Phase3 stub**（21592–78555B，各异 MD5 可假绿）
- 目视均含 `PLACEHOLDER` + `Replace via image_prompts.md` 水印
- 已删 `assets/erbpv/bundled/` 70B tab 占位；脚本信号指向旧路径，live 槽在 `bundled_vault_it/`

## 修复

GenerateImage ×4（prompt 取自 `image_prompts.json`）→ 直拷 `assets/bundled_vault_it/`（未用 `install_generated.py` 1024² 缩放，保留 portrait 比例）→ 1.1–3.3MB，MD5 各异，`audit_placeholders.py` exit 0。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-assets-align-20260706]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-placeholders-gen-20260706]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
