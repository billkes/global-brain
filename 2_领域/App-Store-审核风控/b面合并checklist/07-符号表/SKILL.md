---
name: check-dwarf
description: >-
  B 面合包 check 第 7 步：关闭 iOS release 分支符号表（dSYM）生成，Debug Information Format 在 Debug 和 Release 均配置为 DWARF（不带 dSYM）。
  当用户提到「DWARF」「dSYM」「Debug Information Format」「符号表关闭」时使用。
---

# 07 关闭符号表生成 (DWARF only)

## 检测

```bash
rg 'DEBUG_INFORMATION_FORMAT' <项目>/ios/Runner.xcodeproj/project.pbxproj
```

判定（Runner target 的 Debug 与 Release 两个 `XCBuildConfiguration` 块）：

| 配置 | 期望值 |
|------|--------|
| Debug   | `DEBUG_INFORMATION_FORMAT = dwarf;` |
| Release | `DEBUG_INFORMATION_FORMAT = dwarf;` |

出现 `dwarf-with-dsym` → ❌（需改）。

## 修复

编辑 `ios/Runner.xcodeproj/project.pbxproj`，把 Runner target Debug 与 Release 配置中：

```
DEBUG_INFORMATION_FORMAT = "dwarf-with-dsym";
```

改为：

```
DEBUG_INFORMATION_FORMAT = dwarf;
```

> 仅改 **Runner** target，不动 Pods/RunnerTests。

## 提交信息

```
build(ios): 关闭 dSYM 生成

Runner Debug/Release 的 DEBUG_INFORMATION_FORMAT 改为 dwarf。
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
