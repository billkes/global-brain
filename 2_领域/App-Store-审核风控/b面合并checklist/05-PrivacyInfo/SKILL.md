---
name: check-privacy-info
description: >-
  B 面合包 check 第 5 步：核对 <合并>/ios/Runner/PrivacyInfo.xcprivacy，
  截取 NSPrivacyTrackingDomains 中的 Host（主域，类似 blisslight.uno / blissbreeze.fun / blissmind.fit）
  按固定格式输出给用户 check；与 Step 4 收集到的 4 个生产子域的主域应一致。
  当用户提到「PrivacyInfo」「Privacy Tracking Domains」「xcprivacy」时使用。
---

# 05 iOS 隐私清单 (PrivacyInfo Tracking Domains)

> 路径约定见主 `SKILL.md`。  
> **跑完 run 后定位**：Step 5 **整文件替换** PrivacyInfo；Step 10 只验格式。本步查 **Tracking 主域 vs #4** + **原 A 面 API 声明是否丢失**。

## 检测

### Step 1: 确认文件存在

```bash
ls <合并>/ios/Runner/PrivacyInfo.xcprivacy
```

缺失 → ❌（从 `<原A面>/ios/Runner/PrivacyInfo.xcprivacy` 拷贝作为起点）。

### Step 2: 提取 NSPrivacyTrackingDomains

```bash
rg -A 20 'NSPrivacyTrackingDomains' <合并>/ios/Runner/PrivacyInfo.xcprivacy
```

收集 `<array>` 内所有 `<string>...</string>` 域名。

### Step 3: 截取主 Host

**Tracking Domains 中通常只列 Host（主域），可能 1 个也可能多个**——不要假设 4 个。

对每条 `<string>` 取最右两段（如 `xxx.blisslight.uno` → `blisslight.uno`），去重得到当前应使用的 Host 集合。

### Step 4: 按固定格式输出给用户

```
正式域名：顺序 app/h5/im/log
<app 子域>
<h5 子域>
<im 子域>
<log 子域>
```

> 数据来源：把 Step 4「生产域名」收集到的 4 条完整子域直接复制过来；本步骤只是让用户**用 PrivacyInfo 的 Host 反向核对**——4 条子域的主域应与 PrivacyInfo Host 一致。

### Step 5: 与 A 面对比差异性（必做）

```bash
diff <原A面>/ios/Runner/PrivacyInfo.xcprivacy <合并>/ios/Runner/PrivacyInfo.xcprivacy
```

- 合理变更：`NSPrivacyTrackingDomains` 改成 B 面生产 Host（与 #4 主域一致）
- ❌ **不合理**：Step 5 替换后丢失原 A 面 `NSPrivacyAccessedAPITypes` / `NSPrivacyCollectedDataTypes` 条目

**常见 A 面需保留的 API 类型（有则勿删）：**

| A 面 key | 典型 Reason |
|----------|-------------|
| `NSPrivacyAccessedAPICategoryFileTimestamp` | `C617.1` |
| `NSPrivacyAccessedAPICategoryDiskSpace` | `E174.1` |
| `NSPrivacyAccessedAPICategorySystemBootTime` | B 面 Adjust 等可能新增 `35F9.1` |

判定：**合并 = A 面条目 ∪ B 面必需条目**；仅 Tracking Domains 换 Host，其余 A 面声明不应整段消失。

**Treloo 实案（2026-07-01）**：B 面替换后只剩 `SystemBootTime`，丢失 A 面 `FileTimestamp`/`DiskSpace` → 应从 `<原A面>` 补回。  
**Petloo 实案（2026-07-01）**：只剩 `FileTimestamp`/`UserDefaults`，丢 `SystemBootTime`/`DiskSpace`/`PerformanceData` → `f21c562` 从 `<原A面>` 补回。

### Step 6: 与 #4 主域一致性

#4 四子域主域（如 `royalrise.beer`）应出现在 `NSPrivacyTrackingDomains` 的 Host 集合中（可以只有主域一条）。

## 修复

- 文件缺失：`cp <原A面>/ios/Runner/PrivacyInfo.xcprivacy <合并>/ios/Runner/PrivacyInfo.xcprivacy`
- Host 不匹配：编辑 `NSPrivacyTrackingDomains` 的 `<string>` 节点为用户确认后的 Host
- 字段缺失：从 `<原A面>` 补齐
- 确保 `<合并>/ios/Runner.xcodeproj/project.pbxproj` 把 `PrivacyInfo.xcprivacy` 加入 Runner target 的 Copy Bundle Resources

## 提交信息

```
fix(ios): 校正 PrivacyInfo

- NSPrivacyTrackingDomains 改为 <Host 列表>
- 补回 A 面 <字段列表>
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
