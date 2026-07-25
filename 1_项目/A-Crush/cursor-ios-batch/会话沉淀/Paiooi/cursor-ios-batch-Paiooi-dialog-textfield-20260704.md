# Paiooi audit-8 dialog_textfield

| 项 | 说明 |
|----|------|
| **脚本** | `audit_dialog_textfield.py` → N/A（无 `AlertDialog`+`TextField`） |
| **人工** | `审计计划.md` audit-8 还要求 **sheet** 内 TextField 安全退场 |
| **修复** | `piaiiPopiiDialog`（unfocus + post-frame pop）· `piaiiDeferiiControllerDisposal`（动画 dismissed 后 dispose）置于 `piaii_shared_glyphs.dart` |
| **落点** | `piaii_modal_sheets.dart`：Quick Edit / Vault Save / Daily Check 三处 StatefulWidget sheet |
| **勿漏** | 仅有 `onChanged` 无 controller 的搜索框、全页 Report TextField 不在本步；`piaii_dialogs.dart` 纯文案 AlertDialog 无需 helper |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
