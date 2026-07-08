# h5_shell：vault 子目录 pubspec 未声明导致 bundle 缺 JS/PNG — pitfalls（20260708）

> 来源：Naiioo 灰屏 / Retry · `Unable to load asset: .../zsnar_panels/zsnar_legal_bundled.js`

## 现象

- H5 壳启动后灰屏、Retry，或 `hasRouter:false`
- 构建产物 `flutter_assets/assets/{prefix}_vault/{prefix}_panels/` **为空**
- Flutter `rootBundle.loadString` 与 WKWebView `<script src="{prefix}_panels/...">` 均 404

## 根因

Flutter `pubspec.yaml` 的 `assets:` **只打包声明目录下的直接文件，不递归子目录**。

错误写法（仅根目录）：

```yaml
assets:
  - assets/zsnar_vault/
```

`zsnar_panels/` 内 `*_core.js`、`*_legal_bundled.js`、PNG 全部未进包。

## 修复

显式声明 panels 子目录（路径随包 prefix 变化）：

```yaml
assets:
  - assets/zsnar_vault/
  - assets/zsnar_vault/zsnar_panels/
```

改后必须 **`flutter clean && flutter run`**（Hot Restart 不刷新 asset manifest）。

## 验收

构建后检查 `AssetManifest.json` 含 panels 下全部条目；Simulator 首屏 Splash → Welcome，无 Retry。

## 反模式

- 假设「声明 vault 根目录 = 递归整棵子树」
- 仅用 Flutter 注入 JS 兜底而不修 pubspec（注入同样读不到 bundle）
- pubspec 变更后用 Hot Restart 验收

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/Naiioo/cursor-ios-batch-Naiioo-h5-shell启动与主题-20260708]]
