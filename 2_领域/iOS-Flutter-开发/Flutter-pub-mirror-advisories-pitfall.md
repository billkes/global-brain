# Flutter 国内镜像 pub 依赖踩坑

> 本地 `flutter pub get` / `flutter run` 因 pub 缓存或镜像问题失败，与业务代码无关。  
> 首案 A（advisories）：**Knitio**（87-0630，`Flutter 3.24.5` / `Dart 3.5.4`，2026-06-30）。  
> 首案 B（缓存缺包）：**Steepo**（87-0630，同环境，2026-06-30）。

---

## 两类现象速查

| 类型 | 阶段 | 典型报错 | 修复 |
|------|------|----------|------|
| **A. advisories 缓存损坏** | `pub get` 解析依赖 | `HostedSource._getAdvisories` / Null check | 清 advisories 缓存 → `flutter pub get` |
| **B. pub-cache 缺包** | **Xcode / kernel 编译** | `Error when reading '…/.pub-cache/…/equatable.dart': No such file` | 工程根 `flutter pub get`（必要时 `dart pub cache repair`） |

**区分要点**：A 在 **Downloading packages** 就崩；B 往往 **pod install 成功、Xcode build 才报** 某个 `package:xxx/xxx.dart` 读不到。

---

## A. advisories 缓存损坏

### 现象

`flutter run` 或 `flutter pub get` 在 **Resolving dependencies / Downloading packages** 阶段失败：

```
Null check operator used on a null value
package:pub/src/source/hosted.dart … HostedSource._getAdvisories.readAdvisoriesFromCache
```

`~/.pub-cache/log/pub_log.txt` 常见：

```
PUB_HOSTED_URL: https://pub.flutter-io.cn
```

---

### 根因

- 环境配置了 **`PUB_HOSTED_URL=https://pub.flutter-io.cn`**（或同类国内镜像）。
- Dart pub 解析依赖时会拉取 **security advisories** 并写入  
  `~/.pub-cache/hosted/pub.flutter-io.cn/.cache/*-advisories.json`。
- 镜像 advisories 响应/缓存不完整或损坏时，pub 在 `readAdvisoriesFromCache` 空指针崩溃（dart-lang/pub#4269 同类）。
- **`flutter clean` 后** 必重新 `pub get`，更容易触发（此前 `.dart_tool` 缓存掩盖问题）。

---

### 已验证修复（Knitio 2026-06-30）

在 Flutter 工程根（含 `pubspec.yaml`）执行：

```bash
rm -rf ~/.pub-cache/hosted/pub.flutter-io.cn/.cache/*-advisories.json
flutter pub get
flutter run
```

---

## B. pub-cache 缺包（编译期）

### 现象

`flutter run` 在 **Xcode build** 阶段失败（`pub get` / `pod install` 可能已通过）：

```
lib/.../rised_wallet_bloc.dart:1:8: Error: Error when reading
'…/.pub-cache/hosted/pub.flutter-io.cn/equatable-2.0.8/lib/equatable.dart':
No such file or directory
```

`pubspec.lock` 已锁定该版本，但 `~/.pub-cache/hosted/.../equatable-2.0.8/` 目录不存在或不完整。

### 根因

- 此前 `pub get` 未完成、中断，或缓存被部分清理。
- `.dart_tool/package_config.json` 仍指向 lock 中的包路径，编译器按路径读文件失败。
- **不是**业务 import 写错；首查本地 pub-cache 是否真有对应目录。

### 已验证修复（Steepo 2026-06-30）

在 **含 `pubspec.yaml` 的工程根**（如 `Steepo/`）执行：

```bash
flutter pub get
flutter run
```

验证：`ls ~/.pub-cache/hosted/pub.flutter-io.cn/equatable-2.0.8/lib/equatable.dart` 应存在；  
Steepo 本地 `flutter build ios --simulator --no-codesign` 已通过。

若 `pub get` 仍失败，先走 **A** 清 advisories；仍缺包再 `dart pub cache repair`。

---

## 备选方案

| 方案 | 命令 / 操作 |
|------|-------------|
| 临时切官方源 | `unset PUB_HOSTED_URL` 或 `export PUB_HOSTED_URL=https://pub.dev`，再 `flutter pub get` |
| 离线（lock + 本地已有包） | `flutter pub get --offline` |
| 修整个 pub 缓存 | `dart pub cache repair`（耗时长，影响所有项目） |

---

## 与「Dart 编译器崩溃」的区分

| 报错栈 | 阶段 | 处理 |
|--------|------|------|
| `HostedSource._getAdvisories` | **pub get** | **A**：清 advisories 缓存 / 换源 |
| `Error when reading '…/.pub-cache/…'` | **kernel 编译** | **B**：`flutter pub get` / `dart pub cache repair` |
| `Class._computeOnClause` / `FieldPromotability` | **kernel 编译** | 先确保 pub get 成功；MobX 包查 `.g.dart` / `build_runner` |

- Knitio：**A** 清 advisories + pub get → `flutter run` 正常。  
- Steepo：**B** 补拉 `equatable-2.0.8` → 模拟器 build 正常。

---

## 关联

- 批次本地跑包：`1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md`
- 87-0630 四包索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md`
- 录音 checklist 中的镜像示例（仅 pub get）：`2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md`

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
