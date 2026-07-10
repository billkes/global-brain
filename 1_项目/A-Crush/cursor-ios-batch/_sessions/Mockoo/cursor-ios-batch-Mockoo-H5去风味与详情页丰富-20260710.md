# Mockoo H5 去风味与详情页丰富

> 2026-07-10 · h5_swift_shell · Mockoo-Swift · 活跃批次 task.csv

## 背景

同一会话内连续优化 Mockoo H5 多处 UI：系统原生控件去风味、Recipient/Atlas 页面信息密度提升，并完成 8 次拆分 git 提交。

## 交付摘要

| 主题 | 结论 |
|------|------|
| 音频控制器 | 新增 `AudioPlayer.vue`，隐藏 `<audio>` + 自定义播放/进度/时间；替换 `AudioNoteRecorder`、PinsView、Atlas GiftDetailView 中的 `controls` |
| Recipient 头像 | `MediaImagePicker` 新增 `hero` 变体（4:3 全宽）；`PersonAvatarPicker layout="hero"`；Profile 页顶格大图 |
| Match 向导 Step1 | `WizardPersonView` 改用 `PersonCard` + 分区标题 + `chip--surface`；`PersonCard` 支持 `selected` |
| Atlas 详情 | 商品大图、About、Good fit for（场合/收礼人）、Capsule 入口、相关推荐、Match 快捷按钮 |
| 原生桥接 | iOS 拍照/选图/录音桥接 + `ToneCaptureLane`（同批 commit，非本对话首提但一并落盘） |
| 资源 | 礼物 JPG 种子图更新，移除 `install:assets` / gift-src PNG 流水线 |

## 关键文件

```
Mockoo/h5/src/components/AudioPlayer.vue          # 新建
Mockoo/h5/src/components/AudioNoteRecorder.vue    # 新建
Mockoo/h5/src/components/MediaImagePicker.vue     # hero 变体
Mockoo/h5/src/components/PersonAvatarPicker.vue   # layout prop
Mockoo/h5/src/components/PersonCard.vue           # selected 态
Mockoo/h5/src/views/atlas/GiftDetailView.vue      # 详情丰富
Mockoo/h5/src/views/match/WizardPersonView.vue    # 列表美化
Mockoo/h5/src/views/people/PersonProfileView.vue  # hero 大图
Mockoo/h5/src/views/atlas/PinsView.vue            # AudioPlayer
```

构建：`npm run build:ios` → `ios/Mockoo/Mockoo.html`

## Git 提交（8）

| hash | message |
|------|---------|
| `53a2e21` | assets(h5): 更新礼物种子图并精简资源构建流程 |
| `5ebc354` | feat(ios): 桥接拍照、选图与语音录制能力 |
| `616ab1b` | feat(h5): 新增媒体选择与灵感附件组件 |
| `8f69bd6` | feat(h5): 自定义音频播放器替换系统控件 |
| `e5a397e` | feat(h5): 美化 Match 向导收礼人列表 |
| `304a2b5` | feat(h5): 丰富 Atlas 礼物详情页内容 |
| `5de9881` | style(h5): 优化 Vitrine 视觉与导航体验 |
| `21a8181` | build(h5): 同步 iOS 内嵌 H5 构建产物 |

## 复用要点

| 场景 | 做法 |
|------|------|
| WKWebView 原生 `<audio controls>` 深色系统条 | 隐藏 native + 自绘 pill 播放器（青绿渐变钮 + 细进度条 + mono 时间） |
| 详情/Profile 需大图 | `MediaImagePicker variant="hero"`，卡片 `padding:0` 顶格铺图 |
| 向导/列表与 People 主页一致 | 复用 `PersonCard`，勿手写 `<strong>` 白卡片 |
| Atlas 详情空 | 用种子数据 `occasionScores` / `relationScores` 推导 Good fit；同 region/category 推 related |
| Capsule 跳转 | 路由为 `/app/atlas/capsules/:id`（非 `/capsule/`） |

## 导航

- [[索引-Mockoo]]
- [[MOC-cursor-ios-batch]]
