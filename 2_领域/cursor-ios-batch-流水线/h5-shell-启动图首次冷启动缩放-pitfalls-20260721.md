# h5_shell · 启动图首次冷启动缩放 pitfalls

> 2026-07-21 · 案例：Palioy-Swift / Somaoo-Swift

## 现象

首次安装冷启动时 Launch 图被缩小一截，随后又「弹回」正常；第二次启动往往不再复现。

## 根因倾向

| 点 | 说明 |
|----|------|
| 填充模式 | Veil / Launch `UIImageView` 用了 `scaleToFill` / `scaleAspectFit` |
| 资源 slot | imageset 非 3x / 非 **1125×2436**，系统先按错误尺寸布局再纠正 |
| 验收漏洞 | 只测热启动 / 二次启动，漏了 **删 App 重装首次** |

## 必须

- Launch / Veil：**`scaleAspectFill`** + clipsToBounds
- 真图 **1125×2436**，编组 A 换真图后跑编组 H 压体积（不改像素）
- 验收：**删 App → 重装 → 首次冷启动** 满屏无弹回；Dark + Light 各一次

## 检测

```bash
sips -g pixelWidth -g pixelHeight "$(find <工作区> -path '*launch*imageset/*.png' ! -path '*/build/*' | head -1)"
rg 'scaleAspectFill|scaleToFill|scaleAspectFit|contentMode' <工作区> --glob '*{HostController,WebViewController,Launch}*.{swift,m}'
```

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 规范：流水线 `docs/H5壳启动闪屏规范.md` · `docs/H5壳Pack约束.md` 产包后共性 #1
- checklist：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
- 源对话：`Desktop/对话/2026-07-21-Palioy-Somaoo-产包后双包公共调整.md`
