# App-Store 审核风控 MOC

## 核心笔记

- [[App-Store-Guideline-4.3-Spam]]
- [[0630-4.3复盘结论]]

## Checklist（含 SKILL 脚本）

### A 面研发

- [[2_领域/App-Store-审核风控/a面研发checklist/SKILL]] — 编排入口
  - [[2_领域/App-Store-审核风控/a面研发checklist/01-Flutter移除debug角标/SKILL]]
  - [[2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL]]
  - [[2_领域/App-Store-审核风控/a面研发checklist/03-Flutter图片资源对齐/SKILL]]
  - [[2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL]]
  - [[2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL]]
  - [[2_领域/App-Store-审核风控/a面研发checklist/06-Flutter对话框输入框/SKILL]]
  - [[2_领域/App-Store-审核风控/a面研发checklist/07-Flutter内购loading/SKILL]]
  - [[2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL]]
  - [[2_领域/App-Store-审核风控/a面研发checklist/09-Flutter透明壳黑屏/SKILL]]

### B 面合包

- [[2_领域/App-Store-审核风控/b面合并checklist/SKILL]] — 编排入口
- [[2_领域/App-Store-审核风控/b面合并checklist/B面合包索引模版]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/01-权限配置/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/02-ATS配置/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/03-版本号/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/04-生产域名/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/05-PrivacyInfo/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/06-OneLink/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/07-符号表/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/08-内购库版本/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/09-敏感字符/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/10-ATT权限弹窗/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/11-内购监听/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/12-环境切换标记/SKILL]]
  - [[2_领域/App-Store-审核风控/b面合并checklist/13-切换A面DEBUG日志/SKILL]]

### 带壳 H5 产包后加工（h5-shell-pipeline）

- [[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]] — 编排入口（**12 编组** · 同组禁止拆开）
- [[2_领域/App-Store-审核风控/h5-shell-加工checklist/H5壳加工索引模版]]
- **产包后共性复核（20260721）**：主 SKILL「Palioy / Somaoo」10 项 → 编组 A/D/I/E/F/L；源笔记对话目录 `2026-07-21-Palioy-Somaoo-产包后双包公共调整.md`
- ⚠️ [[2_领域/App-Store-审核风控/h5-shell-事故报告-Rolioo-WKWebView性能-20260714]] — Rolioo 真机点不动/发烫事故
  - **编组 A** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL|启动品牌闪屏]]
  - **编组 B** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL|H5 入口与部署]]
  - **编组 L** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组L-视觉锁合规/SKILL|视觉锁合规]]
  - **编组 C** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组C-IAP壳侧/SKILL|IAP 壳侧]]
  - **编组 D** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组D-H5首屏合规/SKILL|H5 首屏合规]]
  - **编组 I** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组I-默认首发数据/SKILL|默认首发数据]]
  - **编组 E** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组E-H5去风味/SKILL|H5 去风味]]
  - **编组 F** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组F-iOS清单合规/SKILL|iOS 清单]]
  - **编组 G** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组G-xcodebuild编译/SKILL|xcodebuild]]
  - **编组 H** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组H-图片体积/SKILL|图片体积（A 之后）]]
  - **编组 J** [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组J-命名规则合规/SKILL|命名规则合规]]
  - **编组 K** ⚠️ [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组K-WKWebView真机性能/SKILL|WKWebView 真机性能]]

## 关联

- [[iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- [[4_归档/online-doc/MOC-online-doc]]
