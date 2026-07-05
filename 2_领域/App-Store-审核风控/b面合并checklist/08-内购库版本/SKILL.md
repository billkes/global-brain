---
name: check-iap-version
description: >-
  B 面合包 check 第 8 步：Flutter 项目内购库 in_app_purchase 版本必须固定为 3.2.1（不可使用 ^ / >= 区间）。
  当用户提到「in_app_purchase 版本」「IAP 库版本」「3.2.1 固定」时使用。
---

# 08 内购库版本 (in_app_purchase 3.2.1)

## 检测

```bash
rg 'in_app_purchase' <项目>/pubspec.yaml
rg 'in_app_purchase' <项目>/pubspec.lock
```

判定：

- `pubspec.yaml` 中应为 `in_app_purchase: 3.2.1`（**精确版本，不带 `^` / `>=`**）
- `pubspec.lock` 中实际解析版本应为 `3.2.1`

任一不符 → ❌。

## 修复

1. 编辑 `<项目>/pubspec.yaml`：

   ```yaml
   dependencies:
     in_app_purchase: 3.2.1
   ```

2. 执行：

   ```bash
   cd <项目>
   flutter pub get
   ```

3. 复查 `pubspec.lock` 中 `in_app_purchase` 版本为 `3.2.1`。

## 提交信息

```
chore(deps): 固定 in_app_purchase 版本为 3.2.1

避免合包后内购库版本漂移导致行为不一致。
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
