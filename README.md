# PLC ST Pages

个人 Codex Skill：按用户工程命名与排版习惯交付完整 ST 声明和实现页面，供直接复制粘贴。

## 1.0 归档

`v1.0.0` 固定首版 `inoproshop-st-pages` 的原文快照，参考环境为 InoProShop 1.9.1.6。Skill 位于 `inoproshop-st-pages/`，包含入口、调用配置、布局示例和 PLC 编程自查；各文件 SHA-256 见 `release-manifest.json`。该标签对应版本不再修改。

已完成 Skill Creator 格式检查、五类离线代码交付试验和安装哈希核对。未执行目标 IDE 实际编译、PLC 下载或机器运行；归档版本不表示所有生成的程序已获得运行验证。

## 安装与使用

将对应版本的 Skill 文件夹放入个人 Codex skills 目录，并在程序任务中使用 `$inoproshop-st-pages`。默认交付回复中的完整代码页；已有声明和实现分别给出，Action 的局部变量放在所属 POU 声明区。

## 1.1 开发方向

后续使用 `develop/1.1` 分支，将调用名改为 `$plc-st-pages`、显示名改为 `PLC-st-pages`，并扩展为按目标 PLC 平台与软件版本选择语法和接口的通用 ST 工作流。1.1 在开发阶段，不修改 1.0 标签。

仓库内容为 Skill 与版本记录。
