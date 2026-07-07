# uupm 拆借索引

> Sourced from ui-ux-pro-max-skill (MIT License, Copyright (c) 2024 Next Level Builder).

## 源仓库

- 上游：`nextlevelbuilder/ui-ux-pro-max-skill`
- 本地快照：`cursor-ios-batch/data/uupm-source/`
- 归档副本：`3_资源/uupm-源数据/`

## 拆借字段

| uupm 源 | 批次落点 | 用途 |
|---------|----------|------|
| `colors.csv` | `data/decks/uupm-designer-ext.json` → `colorTemperature` | 配色卡池扩容 |
| `typography.csv` | 同上 → `typographyPersonality` | 字体对卡池 |
| `styles.csv` | 同上 → `shapeLanguage` / `heroVisualMotif` | 形态与主视觉 |
| `motion.csv` | 同上 → `interactionFlavor` | 动效时长/曲线 |
| `icons.csv` | 同上 → `iconStyle` | 图标风格 |
| `ui-reasoning.csv` | [[UI反模式速查表]] + Phase PM+UI `${UI_ANTI_PATTERNS_BLOCK}` | 反模式注入 |
| `stacks/flutter.csv` | `docs/Flutter UI规范.md` §11 | Flutter 栈规范对齐 |

## 当前扩展卡池规模

- `colorTemperature`: 192 张
- `heroVisualMotif`: 84 张
- `iconStyle`: 22 张
- `interactionFlavor`: 16 张
- `shapeLanguage`: 84 张
- `typographyPersonality`: 74 张

## 同步命令

```bash
cd cursor-ios-batch
source .venv/bin/activate
python3 -m batch.uupm_deck_sync
```

## 导航

- [[UI反模式速查表]]
- [[2_领域/MOC-领域]]
