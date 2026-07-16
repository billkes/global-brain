# TEST-0714 · Letioo + Meowio 产包收尾与门禁修复

> 日期：2026-07-16 · batch `TEST-0714` · `h5_swift_shell`

## 结论

| 包 | 流水线 | 结果 |
|----|--------|------|
| **Letioo** | 15/15 | ✅ 完成（build.agent 混淆 → dev.h5.gate → native.check 签名 → git.dev） |
| **Meowio** | 12/15 → 待续跑 | dev.h5.gate 已修；待 `git.plan` / `native.check` / `git.dev` |

## Letioo 修复链

1. **build.agent 后 native 预检 44 项** — Swift 壳未做 `transform_identifier` 混淆（`Bridge/`、`SeedBundle/` 语义目录）
   - 修复：`h5-post --fix` → `apply_native_shell_obfuscation()` → `ms_bridge_shell_pe/`、`fsgn_seed_bundle_ll/`
2. **dev.h5.gate 4 项硬门禁**
   - `SettingsView.vue` 缺 `PREVIEW-IMPL:locked` 与 preview marker
   - `defaultSeed.ts` 缺 `buildDefaultPlans()`
   - `game-ui.css` 存在 `font-size < 12px`
3. **native.check 签名** — `project.yml` 中 `DEVELOPMENT_TEAM[sdk=iphoneos*]` 为空 → 写入 `995HYU84B7`

## Meowio 修复链

### build.agent 后 native 预检（首轮）

| 违规 | 根因 | 修复 |
|------|------|------|
| 缺 `nwmkh_arc_slot_31/` 等 VIPER 五层 | Agent 保留模板 `nwmkh_ember_pulse/` | 手动 + 流水线 `apply_native_architecture_folder_rename()` |
| 缺 `namingRuleMeta` | 登记信息未补全 | `repair_naming_rule_meta_ledgers()` |
| xcodegen YAML 解析失败 | `DEVELOPMENT_TEAM` / `PROVISIONING_PROFILE` 断行 | `native_ios_signing._normalize_project_yml_signing()` |

### dev.h5.gate（续跑 12:10 失败）

| 违规 | 修复 |
|------|------|
| 5 个 Tab 页含 `topbar__back` 但未用 `<TopBar>` | Sanctuary/Studio/Journal/Store/Profile 改用 `<TopBar>` + `page-stack` |
| `defaultSeed.ts` 缺 `buildDefaultPlans()` | 补 `[{ id: 'care-day-one', title: 'Day One Sanctuary Care' }]` |

验证：`collect_h5_stack_layout_violations` + `collect_h5_default_seed_violations` + 完整 dev.h5.gate 硬门禁 **0 违规**。

## 流水线脚本改动（已提交 h5-shell-pipeline）

| 文件 | 改动 |
|------|------|
| `native_shell_naming.py` | `entities` 映射；`interactors`/`routers` stub 目录 |
| `native_ios_signing.py` | YAML 断行修复；profile 引号 |
| `pipeline_v3_runner.py` | build.agent 后：namingRuleMeta → 架构重命名 → 混淆 → signing sync |

## 续跑命令

```bash
./run.sh → [1] 产包 → Meowio → [3] 从失败步骤继续
```

## 登记字段（两包共用测试签名）

- `bundleId`: `test.duckegg.ios`
- `teamId`: `995HYU84B7`
- `provisioningProfile`: `duckeggkaifaProfile`
- `CODE_SIGN_STYLE`: Manual

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- Letioo：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- Meowio：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
- TopBar 门禁：[[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]]
- defaultSeed：[[2_领域/cursor-ios-batch-流水线/h5-default-seed-bootstrap未挂载-pitfalls-20260713]]
- 编组 J：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组J-命名规则合规/SKILL]]
