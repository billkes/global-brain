# cursor-ios-batch-h5-shell-shelf-version-20260707

## 结论

- `h5_shell` 壳引入 `shelf` + `shelf_static` 做 `mediaServe` 本地 HTTP 时，**勿用 `shelf: ^1.4.2`**。
- Flutter SDK 固定 `collection 1.18.0`，而 `shelf >=1.4.2` 依赖 `http_parser >=4.1.0` → `collection ^1.19.0`，`flutter pub get` 会直接解依赖失败。
- **修复**：`pubspec.yaml` 钉 `shelf: ^1.4.1`（与 `shelf_static ^1.1.3` 兼容）。

## 适用

- 所有 CSV `mediaServe = shelf+shelf_static HTTP` 的 h5_shell 包（如 Pawioo 重跑 Shell Programmer 阶段）。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- 相关：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-pawioo-shell-bridge-20260707]]
