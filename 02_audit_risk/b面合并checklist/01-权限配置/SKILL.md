---
name: check-permissions
description: >-
  B 面合包 check 第 1 步：用 <原A面>/ios/Runner/Info.plist 对比 <合并>/ios/Runner/Info.plist，
  确保 A 面通用权限（相册/摄像头/麦克风等）未遗漏；B 面新增权限（推送/ATT 等）在此基础上叠加；
  CFBundleName / NSUsageDescription 文案 App 名字大小写正确；Podfile 的 PERMISSION_* 宏与 Info.plist 一一对应。
  当用户提到「权限配置 check」「Info.plist 权限」「PERMISSION_* 宏」「Podfile 权限」时使用。
---

# 01 权限配置

> 路径约定见主 `SKILL.md`「项目目录约定」。

## 检测

### Step 1: 对比权限项

```bash
rg 'NS\w+UsageDescription' <原A面>/ios/Runner/Info.plist -o | sort -u > /tmp/a_perm.txt
rg 'NS\w+UsageDescription' <合并>/ios/Runner/Info.plist -o | sort -u > /tmp/m_perm.txt
diff /tmp/a_perm.txt /tmp/m_perm.txt
```

判定：

- A 面有 / 合并没有 → ❌（A 面权限被丢，**必须补回**，注意 A 面可能有相册/摄像头/麦克风之外的特殊权限）
- 合并有 / A 面没有 → 应为 B 面新申请的合理项（如 `NSUserTrackingUsageDescription`、推送、`NSPhotoLibraryAddUsageDescription` 等），逐项确认

### Step 2: CFBundleName 大小写

```bash
rg -A 1 'CFBundleName' <原A面>/ios/Runner/Info.plist <合并>/ios/Runner/Info.plist
```

合并后通常应为 **首字母大写的 A 面 App 名**（如 `Famioy`，而非 `famioy`），方便系统展示。

### Step 3: 文案 App 名

```bash
rg 'NS\w+UsageDescription' <合并>/ios/Runner/Info.plist -A 1
```

每条 `<string>` 中提到的 App 名字必须为**当前 A 面 App 名**（不是 B 面、不是模板名）。

### Step 4: Podfile PERMISSION_* 宏对齐

```bash
rg 'PERMISSION_' <合并>/ios/Podfile
```

每个 `PERMISSION_*=1` 宏须与 Info.plist 中实际存在的 `NS*UsageDescription` 对应：

| 宏 | 对应 Info.plist key |
|----|---------------------|
| `PERMISSION_CAMERA` | `NSCameraUsageDescription` |
| `PERMISSION_PHOTOS` | `NSPhotoLibraryUsageDescription` |
| `PERMISSION_PHOTOS_ADD_ONLY` | `NSPhotoLibraryAddUsageDescription` |
| `PERMISSION_MICROPHONE` | `NSMicrophoneUsageDescription` |
| `PERMISSION_APP_TRACKING_TRANSPARENCY` / `PERMISSION_TRACKING` | `NSUserTrackingUsageDescription` |
| `PERMISSION_NOTIFICATIONS` | 推送相关声明 |

宏存在但 Info.plist 无对应文案 → ❌ 多余配置，应删除。

## 修复

1. `<合并>/ios/Runner/Info.plist`：
   - 补回 A 面缺失的 `NS*UsageDescription`（从 `<原A面>` 拷贝相应节点）
   - 修正 `CFBundleName` 为正确大小写
   - 修正文案中的 App 名
2. `<合并>/ios/Podfile`：删除无对应文案的 `PERMISSION_*=1`
3. 若改了 Podfile：
   ```bash
   cd <合并>/ios && pod install
   ```

## 提交信息

```
fix(ios): 校正权限配置

- Info.plist 补回 A 面缺失权限：<列表>
- CFBundleName 改为 <Name>
- 文案 App 名修正为 <A面名>
- Podfile 清理多余 PERMISSION_*：<列表>
```
