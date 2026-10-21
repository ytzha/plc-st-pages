# PLC-st-pages 网页兼容包

版本：**1.1.4-dev，开发中**。由仓库中同一份plc-st-pages生成，没有另起一套PLC规则。本地包和GitHub开发分支包含DONE触发时序规则；网页插件仍为1.1.3-dev，按用户要求，只有收到明确同步要求后才更新。本包只包含Skill、通用C工具和使用说明，未创建新的GitHub Release。

## 网页使用：更新现有个人插件

1. 在ChatGPT网页端的新聊天中输入`@`，选择 **Plugin Creator**，找到已有的PLC-st-pages个人插件。该入口须由你的账号提供。
2. 附上本包ZIP，发送包内`CREATE_IN_CHATGPT.md`的内容。它要求更新原插件，不重新设计规则或创建重复项。若创建器无法读取ZIP，解压后提供相应文件，不把“已上传附件”当成已更新。
3. 核对更新保留`skills/plc-st-pages/`入口、参考资料、个人范围和私有可见性；按界面提示刷新或重新安装当前插件。
4. 另开聊天，在`@`菜单中选择PLC-st-pages插件或其Skill。只有你在该任务明确要求C仿真时才运行C模型；否则只做ST静态核对。

本地ZIP并不是网页端已安装插件的凭证。账号插件更新、安装缓存刷新和新聊天调用是不同状态；以对应回读结果为准。网页账号未提供插件入口时可用下面的项目方式。

## 工作区从GitHub导入

适用于有 **Admin > Plugins > Add > Import marketplace** 权限的工作区管理员：

- Source：`https://github.com/ytzha/plc-st-pages`
- Path：留空，目录清单在仓库根下的`.agents/plugins/marketplace.json`。
- Branch, tag, or commit：填写 **develop/1.1**。仓库默认main是1.0归档，不能留空误取旧版本。
- 授权能读取此私有仓库的GitHub账号，导入后检查结果，并安装PLC-st-pages。分享或发布到工作区另由你决定。

本地目录清单用于打包、桌面开发测试或工作区GitHub导入，不会自动同步到普通网页账号。本包不包含账号凭据、工程XML、真实PLC程序或远程执行服务。

## 没有创建入口时：ChatGPT项目

创建一个PLC编程项目，将`PROJECT_INSTRUCTIONS.txt`全文粘贴到项目指令，上传`REFERENCE_BUNDLE.md`；需要工具文件时再上传ZIP。每次从该项目开始聊天，并提供完整页面与需求。

这是使用相同规则的项目方式，不等于注册了原生Skill。普通文件上传不能自动安装插件；仅上传规则也不能创建编译器或独立上下文。

## 验证条件

- 命名、中文注释、紧凑公式、完整页面、最小必要功能与引脚等规则可用于文本交付。
- 只有用户在当前任务明确要求C仿真时，才编写、编译或运行C模型并按指南进行独立ST回读。其他情况按用户描述完成ST并静态核对。
- 用户明确要求仿真但工具不具备时，明确列出缺失阶段，不写“仿真通过”。同一聊天重新审查不算独立回读。
- 随包通用样例的历史证明只适用于其固定字节；不能套用到用户新程序。C通过不等于目标IDE编译、PLC时序或机器验证。

建议先测试：“以下是完整声明和实现，只修改指定注释，其他内容不变，按整页覆盖交付。”再测试一个状态逻辑修改，核对是否准确识别执行环境和未完成验证。

## 文件说明与复建

- `plugin.json`：按当前官方格式的插件入口。
- `skills/plc-st-pages/`：与同版本个人Skill及仓库源逐字节一致的资源。
- `SOURCE-MANIFEST.json`：Skill文件与包内其他内容的SHA-256及验证边界。
- `CREATE_IN_CHATGPT.md`：给网页Plugin Creator的创建请求。
- `PROJECT_INSTRUCTIONS.txt`、`REFERENCE_BUNDLE.md`：没有创建入口时的项目用法。

在源码仓库根目录运行`python tools/build_chatgpt_package.py`可重建；加`--check`核对生成目录、源文件及ZIP是否一致。输出ZIP位于`dist/`，仓库生成目录在`plugins/plc-st-pages/`。不要直接维护该目录内的Skill副本，修改源后重新生成。

依据（2026-10-18核对）：[Skill与网页支持](https://learn.chatgpt.com/docs/build-skills)、[插件打包](https://developers.openai.com/plugins/build/plugins)、[网页创建流程](https://learn.chatgpt.com/docs/build-plugins)、[工作区GitHub导入](https://learn.chatgpt.com/docs/enterprise/plugin-management)、[项目资料和指令](https://learn.chatgpt.com/docs/projects)。入口和权限以账号实际提供为准。
