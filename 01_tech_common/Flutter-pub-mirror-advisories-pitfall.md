# Flutter 国内镜像 pub advisories 踩坑

> 本地 `flutter pub get` / `flutter run` 在依赖解析阶段崩溃，与业务代码无关。  
> 首案：**Knitio**（87-0630，`Flutter 3.24.5` / `Dart 3.5.4`，2026-06-30）。

---

## 现象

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

## 根因

- 环境配置了 **`PUB_HOSTED_URL=https://pub.flutter-io.cn`**（或同类国内镜像）。
- Dart pub 解析依赖时会拉取 **security advisories** 并写入  
  `~/.pub-cache/hosted/pub.flutter-io.cn/.cache/*-advisories.json`。
- 镜像 advisories 响应/缓存不完整或损坏时，pub 在 `readAdvisoriesFromCache` 空指针崩溃（dart-lang/pub#4269 同类）。
- **`flutter clean` 后** 必重新 `pub get`，更容易触发（此前 `.dart_tool` 缓存掩盖问题）。

---

## 已验证修复（Knitio 2026-06-30）

在 Flutter 工程根（含 `pubspec.yaml`）执行：

```bash
rm -rf ~/.pub-cache/hosted/pub.flutter-io.cn/.cache/*-advisories.json
flutter pub get
flutter run
```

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
| `HostedSource._getAdvisories` | **pub get** | 本文：清 advisories 缓存 / 换源 |
| `Class._computeOnClause` / `FieldPromotability` | **kernel 编译** | 先确保 `pub get` 成功；MobX 包查 `.g.dart` / `build_runner` |

Knitio 本地：**清 advisories 缓存 + pub get 成功后 `flutter run` 正常**。

---

## 关联

- 批次本地跑包：`01_tech_common/cursor-ios-batch项目地图.md`
- 87-0630 四包索引：`03_inbox/Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md`
- 录音 checklist 中的镜像示例（仅 pub get）：`02_audit_risk/a面研发checklist/08-Flutter录音回放/SKILL.md`
