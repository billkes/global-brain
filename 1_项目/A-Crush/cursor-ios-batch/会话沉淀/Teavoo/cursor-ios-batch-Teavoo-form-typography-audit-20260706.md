# Teavoo audit-extra-4 form-typography（2026-07-06）

## 结论

PASS，无需改码。Budget Line Editor 与 Tea-house Visit sheet 各 1 处 TextField 均经共享 helper 保证 `style` 与 `hintStyle` 同一 token。

## 模式（推荐）

```dart
// fttez_tone_constants.dart
static TextStyle fttezFieldStyle(BuildContext ctx) =>
    Theme.of(ctx).textTheme.bodyMedium!; // Work Sans 14/400

// fttez_whitelist_primitives.dart
static InputDecoration fttezFieldDecoration(BuildContext ctx, String hint) {
  final style = FttezToneConstants.fttezFieldStyle(ctx);
  return InputDecoration(hintText: hint, hintStyle: style, ...);
}

// 调用方
TextField(
  style: FttezToneConstants.fttezFieldStyle(context),
  decoration: FttezWhitelistPrimitives.fttezFieldDecoration(context, '…'),
)
```

grep 验收：`fttezFieldStyle` 出现于 `style:` 与 `hintStyle:` 同一 helper 链，对齐 `formFieldSpec.hintUsesSameToken`。

## 对比 Mockoo

Mockoo 曾仅设 `InputDecorationTheme.hintStyle=bodyMedium` 而输入走 M3 默认 `bodyLarge`；Teavoo Programmer 阶段用成对 helper 从源头避免该坑。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]]
- 相关：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-form-typography-audit-20260706]]
