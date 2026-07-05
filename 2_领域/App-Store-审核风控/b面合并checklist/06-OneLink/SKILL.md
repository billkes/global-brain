---
name: check-onelink
description: >-
  B 面合包 check 第 6 步：截取 <合并>/ios/Runner/Runner.entitlements 中
  Associated Domains 内形如 <前缀>.onelink.me 的域名按固定格式输出给用户 check。
  当用户提到「OneLink」「Associated Domains」「applinks」「entitlements」时使用。
---

# 06 OneLink (Associated Domains)

> 路径约定见主 `SKILL.md`。`<原A面>` 通常**没有** entitlements 文件，本步骤只看 `<合并>`。

## 检测

### Step 1: 定位 entitlements

```bash
ls <合并>/ios/Runner/Runner.entitlements 2>/dev/null
```

不存在 → ❌（需新增并在 project.pbxproj 中关联到 Runner target 的 `CODE_SIGN_ENTITLEMENTS`）。

### Step 2: 提取 Associated Domains

```bash
rg -A 10 'associated-domains' <合并>/ios/Runner/Runner.entitlements
```

收集 `<string>applinks:...</string>` 项。

### Step 3: 截取 OneLink 域

筛选形如 `applinks:<前缀>.onelink.me` 的项，提取完整域名（含前缀全部字符）。

### Step 4: 按固定格式输出给用户

```
Associate Domain(Onelink) <截取到的 OneLink 全域名>
```

**例：**
```
Associate Domain(Onelink) famioyfkd.onelink.me
```

> 前缀**不一定**就是 A 面名小写——实际可能由营销侧分配（如带后缀 `famioyfkd`）。AI 只负责截取，**由用户判断是否符合后台配置**。

## 修复

用户反馈不正确 → 编辑 `Runner.entitlements` 中 `applinks:` 项为用户提供的正确域名：

```xml
<key>com.apple.developer.associated-domains</key>
<array>
    <string>applinks:<正确前缀>.onelink.me</string>
</array>
```

## 提交信息

```
fix(ios): 修正 OneLink Associated Domain

applinks 改为 <正确前缀>.onelink.me。
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
