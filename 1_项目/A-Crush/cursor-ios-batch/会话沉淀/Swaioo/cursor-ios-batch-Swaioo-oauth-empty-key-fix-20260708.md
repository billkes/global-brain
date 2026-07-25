# Swaioo · 测试环境 oauth 空密钥加密根因与修复

> 日期：2026-07-08  
> 工作区：`/Users/ios-dev/Desktop/projects/Swaioo-Flutter`  
> 分支：`【LanLin_Web_OC_R_Stage_18.2】/feature/ios_1.1.0_rename`  
> 批次：Swaioo 已归档（`task.csv` 外）；本次为 rename 分支合包后接口加密异常排查

## 现象

测试员用网络工具校验接口加密，报：**「接口加密后请求参数异常，无法使用正常密钥解密」**。

提供的密文（base64，512 字节 = 32 AES 块）经 Python 复现客户端 `sealData` 逻辑：**用空串 key `@""` padding 成 32 个 `"0"`（0x30）可解密**，明文为 oauth 请求体，`pkg: test.duckegg.ios`。

## 根因（运行时 log 100% 确认）

**非 Step 6–9 回归**，而是 **`efbe62c` 误删 NetGate 响应处理器中的 `[TEST]/[PROD]` 环境切换标记**。

### 因果链

```
efbe62c 删除 KoNetGate.m 响应里 config URL 检查的 [TEST]/[PROD] 四行块
    ↓
switch_env 无法切换该检查（SwuvaStepuvCounterView.m 不在切换列表）
    ↓
测试环境 config 请求 URL = /config/getAppConfigPostV2（TEST）
响应处理器只匹配 PROD 路径 /setting/res/syncdata_min_table/get
    ↓
config 响应 code==0 但 resolveConfigData（swuvaTrimuvCalendarGap）不触发
    ↓
ko_cipherKey（swuvaSessionuvOrigin）保持 @""（KoQueueConfig 创建时 nil 兜底成空串）
    ↓
oauth 用空 key 加密 → paddedKey = 32×'0' → 服务端用 k2+k3 派生密钥解不开
```

### 修复前 log（测试环境）

```
[KoNet] response .../config/getAppConfigPostV2 decrypt=OK, code=0
[DIAG] ❌ 未匹配config路径! resolveConfigData不会调用
[KoNet] POST .../security/oauth key= retry=3          ← key 为空
[KoNet] response .../security/oauth decrypt=FAIL
```

### 修复后 log（补标记 + switch_env test）

```
[KoNet] response .../config/getAppConfigPostV2 decrypt=OK, code=0
[KoNet] POST .../security/oauth key=75e2b9a2d2844d5e90f1773c19f74d01 retry=3
[KoNet] response .../security/oauth decrypt=OK, code=0
[KoNet] POST .../config/getStrategyPostV2 decrypt=OK, code=0
```

## 已排除项

| 怀疑点 | 结论 |
|--------|------|
| Step 7 方法打乱 | 纯重排，+/- 对称 |
| Step 8 字符串加密 | padding `"0"`→`[@"OAg=" decode]` 正确 |
| Step 9 代码混淆 | 符号表与代码一致 |
| `e773df9` Merge IAP | 仅 2 文件（doc + legal URL） |
| `a10ec85` 内购监听 | 仅签名/pbxproj group name |
| sealData 空串 bug | 预存缺陷（`!key` 不拦 `@""`），非本次主因 |

## 修复

### 代码

在 `SwuvaStepuvCounterView.m`（原 `KoNetGate.m`）响应处理器 `code==0` 分支补回四行标记块：

```objc
// [TEST] API: 获取应用配置
// if ([urlStr containsString:[@"OBdbV1ZeUV8XX11MeUhIe1dWXlFfaFdLTG4K" swuvaExportuvDrillCard]]) {
// [PROD] API: 获取应用配置
if ([urlStr containsString:[@"OBdLXUxMUVZfF0pdSxdLQVZbXFlMWWdVUVZnTFlaVF0XX11M" swuvaExportuvDrillCard]]) {
    [self swuvaTrimuvCalendarGap:reply.swuvaStripuvEdge];
}
```

### Git 提交

| Commit | 说明 |
|--------|------|
| `faf13c9` | fix(ios): 恢复 NetGate 响应处理器的 TEST/PROD 环境切换标记 |
| `9f1b4a2` | chore(ios): 清理 Pods 构建阶段空 inputPaths/outputPaths |

### 操作

补标记后须再执行一次 `switch_env.sh` 切测试环境（该文件原先无标记块，首次切换只改了 Hydrator 等 18 处，NetGate 仍为 PROD 路径）。

## efbe62c 误修说明

`iOS-KoAst-Swift-pitfalls` §2 原记录为「删重复 `[TEST]/[PROD]` 注释块」——意图是去掉**嵌套重复**标记，但 **`efbe62c` 把整个 config 响应 URL 检查的四行块删光**，只留 PROD 生效行，导致 `switch_env` 无法管理该检查。**应恢复四行块，而非仅删重复**。

## 符号表与反混淆

- 路径：`Swaioo/RenameSymbols/Swaioo.json`
- 使用 `classNames` / `methodNames` / `propertyNames` 三段（`allFileNames` 的 `Tmp*` 为候选池，非落地名）
- 关键映射：`KoNetGate`→`SwuvaStepuvCounterView`，`ko_resolveConfigData`→`swuvaTrimuvCalendarGap`，`ko_cipherKey`→`swuvaSessionuvOrigin`，`ko_sealData`→`swuvaSiftuvDrillsByStatus`

## 后续加固（未做，可选）

1. `sealData` / `openData`：`if (!key \|\| key.length == 0) return nil`
2. oauth 前检查 `ko_cipherKey` 非空再发请求
3. B 面 checklist #12 增加 NetGate「config 响应 URL 检查」专项 grep

## 关联

- 万法归一：`/Users/ios-dev/Desktop/projects/WanFaGuiYi/run.sh` 菜单 [3] 步骤 6–9、[11] switch_env
- 接口混淆映射：`config/Swaioo/blossomcore.ink-接口混淆映射表_*.xlsx`

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 踩坑：[[2_领域/iOS-Flutter-开发/iOS-KoAst-Swift-pitfalls]] §6
- checklist #12：[[2_领域/App-Store-审核风控/b面合并checklist/12-环境切换标记/SKILL]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
