# cursor-ios-batch 对话沉淀（2026-06-29 · Phase 9 配图）

> 来源：87-0630 批次 Phase 7 gate、配图策略、流水线 Phase 9  
> 已提炼至 `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` §9–10、`cursor-ios-batch断点续跑.md`

---

## 配图策略（权威）

1. **Phase 3**：脚本写 PLACEHOLDER + `image_prompts.{md,json}`
2. **Phase 4–8**：保持占位，**不** sync / fetch / 程序化换图
3. **Phase 9**：**Cursor Agent** 读 `image_prompts.md`，按 slot **生成** PNG（非 Unsplash/Pexels）
4. **87-0630**（Knitio / Passoo / Steepo / Pureio）：流水线 refactor **不** 自动重跑 assets；需时单独 `generate-assets`

## 关键实现

| 文件 | 作用 |
|------|------|
| `batch/phase7_report_gate.py` | 结构化 tester-report gate（禁 `FAIL` 子串误杀） |
| `batch/phase9_asset_gate.py` | manifest live 路径 ≥5120B |
| `prompts/flutter/phase9_asset_generator.txt` | Agent 配图 prompt |
| `python3 -m batch generate-assets` | 单包 Cursor 多任务入口 |

手动兜底（非默认）：`sync-assets`（程序化 render）、`fetch-assets`（库存图 API）。

## 87-0630 状态（对话时）

- Phase 7：`flutter test` 全绿曾因 FAIL 子串误挂 → gate 修复后可续跑 7/8/9
- Phase 6 done 后 orchestrator 整包跳过 → 续跑 Phase 7+ 需 `--force` 或改 skip 逻辑

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
