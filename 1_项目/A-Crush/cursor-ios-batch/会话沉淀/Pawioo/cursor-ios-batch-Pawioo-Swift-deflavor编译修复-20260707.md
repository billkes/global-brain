# Pawioo · Swift deflavor 编译修复

> 2026-07-07 · `flutter run` 阻塞

## 现象

`flutter run` 编译失败：

```
Swift Compiler Error (Xcode):
'deflavorGestureIfNeeded' is inaccessible due to 'private' protection level
PaaowFlutterViewController.swift:92:25
```

终端更早多次出现 `Application finished` + `the Dart compiler exited unexpectedly`，部分为手动 `^C` 中断；另有 `/selfies/...` GET 日志说明应用曾正常运行。

## 根因

`PaaowWebViewDeflavor` 枚举内 `deflavorGestureIfNeeded` 标为 `private static func`，但同文件 `UIView` extension（swizzle `addGestureRecognizer`）从**枚举外部**调用它。

Swift 规则：`private` 成员仅能在**声明类型及其 extension** 内访问；同文件其他类型的 extension 不可见。

## 修复

**文件**：`Pawioo/ios/Runner/PaaowFlutterViewController.swift`

| 改动 | 说明 |
|------|------|
| `private` → `fileprivate` | 允许同文件内 `UIView.paaow_addGestureRecognizer` 调用 |

```swift
fileprivate static func deflavorGestureIfNeeded(_ view: UIView, _ gesture: UIGestureRecognizer)
```

## 验证

```bash
cd Pawioo && flutter build ios --simulator --no-codesign
# ✓ Built build/ios/iphonesimulator/Runner.app
```

## 关联

- 同文件 deflavor 设计：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-双击放大镜native补齐-20260707]]
- Swift 访问级陷阱：[[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]] §实施陷阱

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
