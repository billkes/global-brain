---
name: afnetworking-netinet6-fix
description: >-
  修复 Xcode 26+（iPhoneSimulator SDK ≥ 26.4）下 AFNetworking 等 Pod 因
  `#import <netinet6/in6.h>` 触发的「Use of private header」编译报错。
  适用于 Flutter / 原生 iOS 工程，通过 Podfile post_install 自动剥离冗余 import。
  当用户提到「netinet6/in6.h」「AFNetworking 编译失败」「private header」「Framework AFNetworking not found」
  「Xcode 26 适配」「Linker command failed」时使用。
---

# AFNetworking netinet6 编译修复 (Xcode 26+ SDK Fix)

## 背景

升级到 Xcode 26+ 后，iOS 工程在 `use_frameworks!` + `use_modular_headers!` 配置下，
任何源码中直接 `#import <netinet6/in6.h>` 的三方库都会触发模块私有头文件限制，导致编译失败。

**典型受影响库：** AFNetworking、Reachability、Segment Analytics 等。

**推荐修复方式：** 在 `ios/Podfile` 的 `post_install` 中自动删除冗余 import，每次 `pod install` 后持久生效。

---

## 问题识别

### 典型报错

```
Use of private header from outside its module: 'netinet6/in6.h'
```

常见文件位置：

```
Pods/AFNetworking/AFNetworking/AFNetworkReachabilityManager.m:26:9
Pods/AFNetworking/AFNetworking/AFHTTPSessionManager.m:32:9
```

伴随的次级报错（根因修复后会一并消失）：

```
Framework 'AFNetworking' not found
Linker command failed with exit code 1
```

### 根本原因

新版 SDK 在 `netinet.modulemap` 中将 `netinet6/in6.h` 声明为模块私有头：

```
module Darwin.POSIX.netinet {
  module in {
    header "netinet/in.h"
    private textual header "netinet6/in6.h"
    export *
  }
}
```

该 `#import` 本身是**多余的**——`netinet/in.h` 已间接包含所需 IPv6 定义，**删除该行不影响功能**。

---

## 修复流程

### Step 1: 确认工程类型与 Podfile 路径

1. 定位 `ios/Podfile`（Flutter 工程在 `{project_root}/ios/Podfile`）
2. 确认存在 `post_install do |installer| ... end` 代码块
3. 若不存在 `post_install`，在文件末尾、`end`（target 块结束）之前新建一个

### Step 2: 检查是否已应用修复

在 `ios/Podfile` 中搜索以下任一特征，**已存在则跳过 Step 3**：

- `netinet6/in6.h`
- `[post_install] Patched netinet6/in6.h`

同时可全局搜索 Pods 源码确认问题行是否仍存在：

```bash
rg '#import <netinet6/in6.h>' ios/Pods --glob '*.{m,mm}'
```

### Step 3: 注入 post_install 补丁脚本

在 `post_install do |installer| ... end` 内部、**紧贴末尾 `end` 之前**插入：

```ruby
  # Fix: Xcode 26+ SDK marks netinet6/in6.h as a module-private header, so the
  # redundant `#import <netinet6/in6.h>` (already covered by netinet/in.h) breaks
  # the build for AFNetworking and similar pods. Strip the line after each install.
  Dir.glob(File.join(File.dirname(__FILE__), 'Pods', '**', '*.{m,mm}')).each do |file|
    content = File.read(file)
    if content.include?("#import <netinet6/in6.h>")
      content = content.gsub("#import <netinet6/in6.h>\n", '')
      File.chmod(0644, file)
      File.write(file, content)
      puts "[post_install] Patched netinet6/in6.h in #{file}"
    end
  end
```

**注意：**
- 脚本必须放在 `post_install` 块内，不要放在 target 块外
- 不要重复插入同一段脚本
- `Dir.glob` 会扫描所有 Pod 的 `.m` / `.mm` 文件，无需为每个库单独处理

### Step 4: 执行 pod install

在 `ios` 目录执行（Flutter 工程若提示缺少 `Generated.xcconfig`，先在工程根目录执行 `flutter pub get`）：

```bash
cd ios
pod install
```

**成功标志：** 日志中出现类似输出：

```
[post_install] Patched netinet6/in6.h in .../AFHTTPSessionManager.m
[post_install] Patched netinet6/in6.h in .../AFNetworkReachabilityManager.m
```

若没有任何 Pod 含该 import，无日志也属正常——说明问题已被清除或工程本身无此依赖。

### Step 5: 验证编译

1. 在 Xcode 执行 **Product → Clean Build Folder（⇧⌘K）**
2. 重新 Build，确认 `netinet6/in6.h` 与 `Framework 'AFNetworking' not found` 报错消失
3. 再次执行 `rg '#import <netinet6/in6.h>' ios/Pods --glob '*.{m,mm}'`，应无匹配

---

## 完整输出格式要求

修复完成后，向用户输出以下内容：

### Part 1: 修复摘要

```
## AFNetworking netinet6 修复结果

- 工程路径: {project_root}
- Podfile 路径: {ios/Podfile}
- 修复方式: post_install 自动剥离 `#import <netinet6/in6.h>`
- pod install: {成功 / 失败}
- 已修补文件数: {N}
```

### Part 2: 修补文件列表

列出 `pod install` 日志中所有 `[post_install] Patched netinet6/in6.h in ...` 行；
若无输出，说明 Pods 中已无该 import。

### Part 3: 验证结论

```
| 检查项 | 结果 | 说明 |
|--------|------|------|
| Podfile 已注入 post_install 脚本 | ✅/❌ | ... |
| pod install 成功 | ✅/❌ | ... |
| Pods 中无 netinet6/in6.h import | ✅/❌ | rg 搜索结果 |
| 编译报错消失 | ✅/⚠️/❌ | 需用户在 Xcode 确认 |
| 最终判定 | ✅/❌ | ... |
```

---

## 临时方案（仅本机验证，不推荐提交）

直接修改 Pods 源码（`pod install` / `pod update` 后会失效）：

```objc
// AFNetworkReachabilityManager.m / AFHTTPSessionManager.m
#import <netinet/in.h>
// #import <netinet6/in6.h>   ← 注释或删除这一行
```

**AI 不得仅采用此方案作为最终交付**——必须优先完成 Podfile post_install 持久化修复。

---

## 修复后操作

### 情况一：修复成功（最终判定为 ✅）

向用户说明：
1. 已修改 `ios/Podfile`，后续每次 `pod install` 会自动应用补丁
2. 请在 Xcode Clean Build Folder 后重新编译确认
3. 可将 `ios/Podfile` 变更纳入正常 git commit（无需 empty commit）

建议 commit message 格式：

```
fix(ios): strip redundant netinet6/in6.h import for Xcode 26+ SDK

- Add post_install hook to remove private header import from Pods
- Fixes AFNetworking compile error on Xcode 26+
```

**仅在用户明确要求时才执行 git commit。**

### 情况二：修复失败或无法验证（最终判定为 ❌）

向用户报告：

```
## ❌ netinet6 修复未完成

### 问题描述
{具体失败原因}

### 已尝试步骤
- {Step N 执行情况}

### 建议处理方式
{下一步操作，如检查 Podfile 语法、确认 Xcode 版本、手动 pod install 等}
```

---

## 注意事项

- 该问题源于 SDK 行为变化，AFNetworking 官方已停止维护（长期建议迁移 Alamofire），预计不会在上游修复
- 已应用本修复的工程：
  - `A/Sofroy-Flutter/Sofroy/sofroy/ios`
  - `B/CodeBase-Web-Eva-OC/ios`
- `Dir.glob` 全局扫描会覆盖所有含该 import 的 Pod，无需为每个库单独写补丁
- 不要直接长期修改 `Pods/` 目录下的文件——应通过 Podfile `post_install` 持久化
- Flutter 工程务必先 `flutter pub get` 再 `pod install`，避免 `Generated.xcconfig` 缺失

## 导航
- 归档：[[4_归档/MOC-归档]]
