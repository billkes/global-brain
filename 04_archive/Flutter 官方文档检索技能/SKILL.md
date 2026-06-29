---
name: flutter-docs-skill
description: 基于 Flutter 官方文档仓库的精准开发技能。当用户涉及 Flutter Widget 使用、API 查询、Dart 语法、布局方案、状态管理、性能优化或跨平台适配时,优先检索本地 website-main 官方文档而非依赖训练数据。
---

# Flutter 官方文档检索技能

## 文档库配置

**本地文档路径**: `website-main/`  
**有效格式**: `.md`（文档）、`.dart`（代码示例）  
**排除格式**: `.png` `.jpg` `.webp` `.gif` `.svg` `.fig` `.sketch` `.graffle` `.drawio` `.scss` `.yaml` `.yml` `.json` `.sh` `.arb` `.plist` `.html` `.txt` `.metadata` `.editorconfig` `.firebaserc` `.gitattributes` `.gitignore`

**目录结构速查**:
```
website-main/
├── sites/docs/src/content/    # 核心文档源码（优先检索）
│   ├── ui/                    # Widget、布局、动画、交互
│   │   ├── widgets/           # Widget 详解
│   │   ├── layout/            # 布局方案
│   │   ├── animations/        # 动画效果
│   │   ├── interactivity/     # 手势与交互
│   │   ├── navigation/        # 路由导航
│   │   ├── accessibility/     # 无障碍访问
│   │   └── adaptive-responsive/ # 响应式设计
│   ├── data-and-backend/      # 数据与后端
│   │   ├── state-mgmt/        # 状态管理（Provider/Riverpod等）
│   │   ├── networking/        # 网络请求
│   │   ├── persistence/       # 本地存储
│   │   └── serialization/     # JSON 序列化
│   ├── platform-integration/  # 平台集成
│   │   ├── android/           # Android 平台适配
│   │   ├── ios/               # iOS 平台适配
│   │   ├── web/               # Web 平台适配
│   │   ├── desktop/           # 桌面端（Linux/macOS/Windows）
│   │   └── platform-channels/ # 原生代码交互
│   ├── deployment/            # 部署与发布
│   │   ├── android.md         # Android 构建发布
│   │   ├── ios.md             # iOS 构建发布
│   │   ├── web.md             # Web 部署
│   │   └── obfuscate.md       # 代码混淆
│   ├── install/               # 安装与环境配置
│   ├── perf/                  # 性能优化
│   ├── testing/               # 测试指南
│   ├── tools/                 # 开发工具（DevTools等）
│   ├── app-architecture/      # 应用架构设计
│   └── cookbook/              # 实用教程合集
├── examples/                  # 官方示例代码（.dart 优先）
│   ├── animation/             # 动画示例
│   ├── layout/                # 布局示例
│   ├── cookbook/              # 教程配套代码
│   └── platform_integration/  # 平台集成示例
└── packages/                  # 文档工具包
    └── excerpter/             # 代码片段提取器
```

## 检索优先级

| 优先级 | 目录/类型 | 用途 |
|--------|-----------|------|
| P0 | `sites/docs/src/content/ui/` + `.md` | Widget API、布局方案、动画、交互 |
| P1 | `sites/docs/src/content/data-and-backend/` + `.md` | Provider/Riverpod、网络请求、本地存储、JSON 序列化 |
| P2 | `sites/docs/src/content/platform-integration/` + `.md` | 平台通道、权限、原生代码、跨平台适配 |
| P3 | `examples/` + `.dart` | 可运行代码参考 |
| P4 | `sites/docs/src/content/deployment/` + `.md` | 性能优化、构建配置、发布流程 |
| P5 | `sites/docs/src/content/testing/` + `.md` | 单元测试、Widget 测试、集成测试 |

## 使用规则

1. **API 查询**: 用户问 `ListView.builder` 或 `AnimatedContainer` 时，先检索 `sites/docs/src/content/ui/` 下相关 `.md`，提取参数说明和代码示例
2. **代码生成**: 需要 Dart 代码时，参考 `examples/` 中的官方写法，确保语法和 API 版本与文档一致
3. **版本敏感问题**: Flutter API 变动频繁，优先以本地文档为准；若本地无结果，标注"文档未覆盖，建议核实版本"
4. **排除干扰**: 绝不检索 `assets/`、`*.png`、`*.jpg` 等二进制文件
5. **路径修正**: 所有文档引用必须基于 `sites/docs/src/content/` 而非过时的 `src/content/`

## 响应格式

- 引用文档时标注来源路径（如 `sites/docs/src/content/ui/widgets/index.md`）
- 代码块注明引用自官方示例或文档推导
- 若本地文档无匹配内容，明确告知用户而非编造
