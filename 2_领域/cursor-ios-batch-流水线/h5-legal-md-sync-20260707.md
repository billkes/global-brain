# h5_shell 协议 MD 与 H5 内嵌正文 + Modal UI 同步

> **根因**：PM 产 MD、H5 Agent 手写摘要/br-dump；审计只验存在。  
> **解法（2026-07-07）**：`sync_h5_legal_bundled.py` + `audit_h5_legal_bundled.py`（audit-5b）；Legal kit + `audit_h5_legal_ui.py`（audit-5c）。

## 用法

```bash
python3 cursor-ios-batch/scripts/batch/sync_h5_legal_bundled.py output/<App>-Flutter/<App>
python3 cursor-ios-batch/scripts/a_side/audit_h5_legal_bundled.py output/<App>-Flutter/<App>
python3 cursor-ios-batch/scripts/a_side/audit_h5_legal_ui.py output/<App>-Flutter/<App>
```

Kit：`cursor-ios-batch/data/static/h5_legal_kit/` · 规范：`docs/H5壳Legal弹层规范.md`

## 滚动去风味

Legal 滚动区 **禁止** web 滚动条（《H5去风味规范》§4）；用 `mask-image` 底部渐变 + `scrollbar-width: none`。

## 导航

- 上行：[[MOC-cursor-ios-batch-流水线]]
- 相关：[[h5-legal-modal-ui-kit-20260707]]
