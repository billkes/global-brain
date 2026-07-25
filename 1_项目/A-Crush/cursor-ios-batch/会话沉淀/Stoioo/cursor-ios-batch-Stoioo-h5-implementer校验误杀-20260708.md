# Stoioo：H5 Implementer 硬校验误杀（h5_monolith）（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · 登记 `h5VaultPattern: h5_monolith` · `dartCodePrefix: rvszp`。

## 现象

Programmer 阶段 Shell Agent ✅（`flutter analyze` 0 error），H5 Implementer 完成后 pipeline 硬 FAIL：

```
H5 vault verify failed:
  RENDER: missing vault *_render.js for Legal overlay
  RENDER: missing vault *_render.js
```

`.build-state.json`：`phase_programmer: failed` · `phase_programmer_failure_reason: H5 Implementer Agent 未成功`。

## 磁盘 vs 校验预期

| 存在 | 缺失（modular 假设） |
|------|---------------------|
| `assets/rvszp_vault/rvszp_entry.htm`（内联 Legal/Welcome/overlay/router） | `rvszp_panels/rvszp_render.js` |
| `rvszp_panels/`（PNG + `rvszp_legal_bundled.js`） | `rvszp_core.js` |

`entry.htm` 已含 `formatLegalBody` · `renderLegal` · `OVERLAY_PATHS` · stacked `dispatch`（L328–345、L600–667）。

## 修复

流水线侧方案 A：[[../_cross/cursor-ios-batch-h5-monolith-verify与selection-compat-20260708]]。

修后本地复验 `verify_h5_legal_ui` / `verify_h5_overlay_stack` 均为空。

## 续跑

```bash
cd cursor-ios-batch && ./run.sh
```

断点应从 Programmer（H5 Implementer 重验）继续；无需重跑 Plan。

## 次要线索（未阻塞本次 FAIL）

- `pubspec.yaml` 残留 `assets/rv_bundled_vault_pu_zp/` 与真实 `rvszp_vault` 不一致
- `h5_bundle_gate` 可能对 monolith + `rvszp_panels/` 子目录出软警告

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[../_cross/cursor-ios-batch-h5-monolith-verify与selection-compat-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-monolith-hard-verify-pitfalls-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
