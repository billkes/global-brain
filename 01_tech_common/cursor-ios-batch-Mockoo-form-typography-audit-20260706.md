# Mockoo audit-extra-4 form-typography（2026-07-06）

## 现象

Add Version Stamp / New Journal bottom sheet 的 TextField 仅依赖 `InputDecorationTheme.hintStyle=bodyMedium`；输入文字走 M3 默认 `bodyLarge`（16pt），与 hint 字号不一致。

## 修复

每个 form sheet TextField 须**成对**显式：

```dart
style: Theme.of(context).textTheme.bodyMedium,
decoration: InputDecoration(
  hintText: '…',
  hintStyle: Theme.of(context).textTheme.bodyMedium,
),
```

grep 验收：`style` 与 `hintStyle` 同一 token（`bodyMedium` / Inter 14/400），对齐 `formFieldSpec.hintUsesSameToken`。

## 适用

cursor-ios-batch 四包 `formFieldSpec.textStyleToken=bodyMedium` + audit-extra-4 form-typography。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
