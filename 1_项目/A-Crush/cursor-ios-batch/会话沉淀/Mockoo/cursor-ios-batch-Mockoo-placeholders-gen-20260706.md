# Mockoo audit-12 placeholders GenerateImage

> 日期：2026-07-06 · 包：Mockoo · check：audit-12

## 症状

- 6 live PNG 全为 Phase3 scaffold stub（2258–40159B）：纯色块或带 `Replace via image_prompts.md` / `PLACEHOLDER` 水印
- `audit_placeholders.py` 仅查 **MD5 重复**，各色 stub MD5 各异可假绿；须 Agent 目视 + ≥5120B 判据
- `root_kqa_grain_layer_dy` 虽 40KB 仍含水印文案，不可仅凭体积放行

## 修复

GenerateImage ×6（prompt 取自 `image_prompts.json`）→ `install_generated.py --force` → 672KB–1.86MB，MD5 各异，脚本 exit 0。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/cursor-ios-batch-Temioo-placeholders-gen-20260706]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Mockoo]]
