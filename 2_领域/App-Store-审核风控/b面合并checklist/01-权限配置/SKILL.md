---
name: check-permissions
description: >-
  B 面合包 check 第 1 步（run Step 0–10 后增量）：diff 原 A 面 Info.plist 权限、Debug 残留（Bonjour/中文 LocalNetwork）、
  CFBundleName/DisplayName、Podfile PERMISSION_* 与 plist 双向对齐。Step 6 已写 ATS/ATT 文案时不重复。
---

# 01 权限配置

> 路径约定见主 `SKILL.md`「项目目录约定」。  
> **跑完 run 后定位**：Step 6 已写 ATS/版本/ATT 文案/Podfile 基础宏；本步查 **与原 A 面 diff + 流水线漏项**（Debug 残留、宏↔plist 反向）。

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

**反向**：Info.plist 有 `NS*UsageDescription` 但 Podfile 无对应 `PERMISSION_*` → ⚠️（Flutter 运行时可能不弹该权限）。

### Step 5: Debug / 合包残留（Step 6 不查）

```bash
rg 'NSBonjourServices|_dartobservatory' <合并>/ios/Runner/Info.plist
rg 'NSLocalNetworkUsageDescription' <合并>/ios/Runner/Info.plist -A 1
```

| 现象 | 判定 |
|------|------|
| `NSBonjourServices` 含 `_dartobservatory._tcp` | ❌ Flutter Debug 残留，删除整段 `NSBonjourServices` |
| `NSLocalNetworkUsageDescription` 为中文占位（如「本地网络权限」）且无 Bonjour 业务 | ❌ 删除该 key，或改为与 A 面一致的英文 Treloo 风格文案 |
| 无上述项 | ✅ |

**Treloo 实案（2026-07-01）**：合包带入 Bonjour + 中文 LocalNetwork → 删两项即可。  
**Petloo 实案（2026-07-01）**：同 Treloo 模式 → `d3cbdf1` 删 Bonjour/LocalNetwork + ATT 文案含 Petloo。  
**Runioy 实案（2026-07-02）**：同 Treloo 模式 → `2021e82` 删 Bonjour/LocalNetwork。

### Step 6: CFBundleDisplayName

```bash
rg -A 1 'CFBundleDisplayName|CFBundleName' <合并>/ios/Runner/Info.plist
```

`CFBundleDisplayName` 与 `CFBundleName` 均应为 **首字母大写 A 面名**（Step 3 通常已设 DisplayName，但 Name 可能仍为旧小写）。

## 修复

1. `<合并>/ios/Runner/Info.plist`：
   - 补回 A 面缺失的 `NS*UsageDescription`（从 `<原A面>` 拷贝相应节点）
   - 修正 `CFBundleName` / `CFBundleDisplayName` 为正确大小写
   - 修正文案中的 App 名
   - 删除 `NSBonjourServices`（Debug 残留）及无必要的 `NSLocalNetworkUsageDescription`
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

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
