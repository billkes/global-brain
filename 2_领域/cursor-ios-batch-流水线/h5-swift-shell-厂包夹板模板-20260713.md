# h5_swift_shell 厂包夹板模板（2026-07-13）

> 将 `Mockoo-Swift` 与 `Prepoo-Swift` 两个 h5_swift_shell 工程抽象为可复用的锁定模板，作为 `h5-shell-pipeline` 的厂包夹板。基础夹板只提供不受编程风格与命名规则影响的稳定资产；Swift 源文件由 Programmer Agent 根据 `task.csv` 风格与命名规则生成后覆盖。

## 背景

- `Prepoo-Swift`：标准英文命名、集中式 `Bridge/`、`WKScriptMessageHandler` + ViewModel 架构。
- `Mockoo-Swift`：德国 persona 风格、混淆前缀、`nested_role_leaf` 分散模块、iframe URL scheme。
- 本模板锁定 `wkwebview_swift` 技术站（七维），但不锁定 Swift 代码组织方式。代码组织方式由 `task.csv` 的 **编程风格** 与 **命名规则** 决定。

## 模板位置

```
e:\projects\h5-shell-pipeline\data\static\templates\swift_shell\
```

## 锁定技术站

| 维度 | 锁定值 |
|------|--------|
| `webviewEngine` | `wkwebview_swift` |
| `bridgeCallStyle` | `WKScriptMessageHandler.postMessage(JSON)` |
| `bridgeCallbackStyle` | `evaluateJavaScript(callbackId(data))` |
| `bridgeEnvelope` | `{action,data} minimal` |
| `mediaServe` | `WKURLSchemeHandler local vault` |
| `bridgeErrorCode` | `string enum`（如 `PERMISSION_DENIED`） |
| `bridgeInjectTiming` | `WKUserScript atDocumentStart` |

## 目录结构

```
swift_shell/
├── template.json              # 模板元数据：锁定维度、占位符、入口文件
├── apply.py                   # 占位符替换脚本 + 尝试调用 xcodegen 生成 .xcodeproj
├── README.md                  # 模板使用说明
├── examples/                  # 风格示例（非基础模板）
│   ├── standard/              # Prepoo 风格完整参考实现
│   └── german_persona/        # Mockoo 风格文档
└── {{APP_NAME}}/              # 基础夹板：场包时拷贝并重命名
    ├── 本包登记信息.json        # 登记信息占位
    ├── project.yml              # xcodegen 工程描述（macOS 上生成 .xcodeproj）
    ├── ios/
    │   └── {{APP_NAME}}/
    │       ├── {{APP_NAME}}.html          # H5 入口占位（含锁定 Bridge JS）
    │       ├── Info.plist                 # Bundle 与权限配置模板
    │       ├── Assets.xcassets/           # 图标、启动背景、占位图
    │       └── README.md                  # 说明：Swift 文件由场包生成
    └── h5/
        └── README.md          # H5 业务包接入说明
```

## 占位符清单

| 占位符 | 含义 | 示例 |
|--------|------|------|
| `{{APP_NAME}}` | App 显示名（PascalCase） | `Prepoo` |
| `{{APP_NAME_LOWER}}` | App 小写标识 | `prepoo` |
| `{{PREFIX}}` | 壳代码混淆前缀 | `erbpv` |
| `{{APP_SLUG}}` | H5 远程路径 slug | `prepoo` |
| `{{H5_HOST}}` | H5 生产域名 | `test.darin.beauty` |
| `{{BUNDLE_ID}}` | iOS Bundle Identifier（流水线测试阶段固定） | `test.duckegg.ios` |
| `{{TEAM_ID}}` | Apple Development Team ID | `XXXXXXXXXX` |
| `{{ASSET_SCHEME}}` | 本地资源自定义 Scheme | `prepoo-asset` |

> 流水线阶段 `bundleId` 固定为 `test.duckegg.ios`，不随应用名变化；可通过环境变量 `XCODE_BUNDLE_ID` 或 `config.yaml` 的 `xcode.bundle_id` 修改。

## 场包流程

1. 流水线脚本将 `swift_shell/{{APP_NAME}}` 复制到目标业务包目录。
2. 调用 `apply.py` 填充占位符；若 macOS 上已安装 [xcodegen](https://github.com/yonaskolb/XcodeGen)，则自动根据 `project.yml` 生成 `.xcodeproj`。
3. Programmer Agent 根据 `task.csv` 的 **编程风格** 与 **命名规则** 生成本包 Swift 源文件（App.swift、Bridge/ViewModel/Controller 等），覆盖到 `ios/{{APP_NAME}}/` 下。
4. 将业务包已有的 `h5/` 构建产物覆盖到模板中的 `h5/` 目录，最终由壳加载远程或本地 H5 入口。

> 当前模板在 Windows 上无法直接生成 `.xcodeproj`（xcodegen 仅支持 macOS），`apply.py` 会跳过该步骤并在 stderr 给出提示；在 macOS 上安装 `xcodegen`（`brew install xcodegen`）后即可自动完成。

## 风格示例

- `examples/standard/` — 标准英文命名、集中式 `Bridge/`（对应 `Prepoo-Swift`）
- `examples/german_persona/` — 德国 persona 混淆前缀、`nested_role_leaf` 分散模块（对应 `Mockoo-Swift`）

## 约束

- Swift 侧仅实现原生容器 + Bridge，**不得**实现可见业务 UI（Welcome、TabBar、Shop 等）。
- 禁止出现 `index.html`、`assets/h5/` 等含 `h5`/`web`/`bridge`/`webview` 的公共符号。
- `LaunchScreen` 必须为纯色，颜色与 H5 首帧背景一致。
- 协议与 Legal 内容优先使用 H5 vault 内置文本，禁止外链作为主路径。
- `shellReady` 为固定能力，H5 首帧绘制后上报，原生撤 LaunchVeil。

## 关联

- 协议文档：`h5-shell-pipeline/docs/H5-Bridge协议.md`
- Swift 实现规范：`h5-shell-pipeline/docs/H5壳Swift实现规范.md`（2026-07-13 新增；含 WKWebView 配置、Bridge 两种实现、WKURLSchemeHandler、启动闪屏、IAP、去风味、命名约定）
- Prompt：`h5-shell-pipeline/prompts/flutter/phase_h5_shell_swift_programmer.txt`
- Pack 类型：`h5-shell-pipeline/scripts/batch/pack_type.py`
- 先例：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]、[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Mockoo]]

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
