## Pawioo coin store 审计补丁（audit-extra-2）

- H5 Coin Store 至少需同时具备：余额 Hero、Regular 两列网格、Promo 横向区、购买处理中全屏 barrier（锁定交互）。
- 仅有 `purchase` 按钮直调 bridge 不够；应统一走异步购买入口，在请求期间展示 barrier，完成后再回收并刷新店铺视图。

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
