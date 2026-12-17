# PLC-st-pages

**当前开发版 `1.1.23-dev`** · 默认分支 `main` · [查看完整规则](plc-st-pages/SKILL.md)

按目标 PLC 平台、软件和库版本编写或修改 ST 程序。先用简短文字和流程图对齐思路，确认后编写，静态核对后按编辑区交付可直接复制的完整 `.st` 文件。

## 安装与使用

1. [下载 main 分支 ZIP](https://github.com/ytzha/plc-st-pages/archive/refs/heads/main.zip) 并解压。将解压后的 `plc-st-pages-main/plc-st-pages/` 整个文件夹复制到 `~/.agents/skills/`。Windows 下安装后应能找到 `%USERPROFILE%\.agents\skills\plc-st-pages\SKILL.md`。
2. 新开 Codex 会话，输入 `$plc-st-pages` 和需求。修改已有程序时，附上最新完整页面或只读工程导出。

例如，`$plc-st-pages 给 HMI 增加一个生产计数显示，先查现有变量和映射，再给我看修改思路。`

## 当前规则

- **HMI 或外部通信直接读写的接口变量统一放在全局变量表（GVL）**，也可使用已公开的全局结构体成员。优先沿用现有接口表、变量名、地址和映射。PLC 内部中间量按实际作用域声明。
- 提方案前按工程路径核对已有程序、FB 实例和数据定义，依次考虑原样复用、兼容扩展和最小新增。公开映射未核实的结构保留原布局。
- 同时考虑逻辑复杂度和变量数量。一个用途明确的变量能明显简化条件或时序时，可以新增。同样清楚时选变量更少的写法。
- 优先从现有完成点直接赋值或传递一个完成标志。本次已知错误按需求直接修正，额外防护以明确需求或已查实的严重后果为依据，尽量只补必要一处。
- 新建功能块沿用约定的引脚时序，既有功能块只在明确要求时调整完成握手，内部按功能简洁实现；用户明确要求并提供模板时才严格对齐。
- 默认每个粘贴区交付一个完整的 `.st` 文件。用户明确要在聊天里复制，或无法提供可访问的文件时，按粘贴区给完整代码块。Action 变量属于父 POU。
- 新变量默认英文、中文声明注释，命令xCmd、状态xSts；旧名和范围外逻辑保持。短公式紧凑排布，新页Tab缩进。
- 确需流程步时默认0、100、200，允许150等中间插步；局部修改保留旧步号。一次性动作正常路径保持触发至本次完成，再撤销并转步。
- 核对扫描顺序、真实库接口、数值/单位、数组/内存及跨页依赖。静态核对、目标IDE编译和现场验证分别报告。
- 工程导出只读，不生成PLCopenXML或擅自改写LD/FBD；实际工程修改和设备操作以用户授权为准。

## 参考资料

- 编写与检查可查阅[功能块引脚时序](plc-st-pages/references/fb-pin-semantics.md)、[命名与布局](plc-st-pages/references/style-examples.md)和 [PLC 编程自查](plc-st-pages/references/plc-review.md)。
- 在本机查找工程对象、写入 ST、另存或离线编译时，参阅 [InoProShop ScriptEngine 操作与实测](plc-st-pages/references/inoproshop-scriptengine.md)和 [V1.9.1.6 接口索引](plc-st-pages/references/inoproshop-scriptengine-api-index.md)。

[个人 ChatGPT 插件](https://chatgpt.com/plugins/plugins_6ad4c233acac8191a1737ccf8e09f838)独立更新，GitHub 开发版的变更不会自动同步到网页版。详见[执行环境边界](plc-st-pages/references/web-execution.md)和[网页插件记录](chatgpt/ACCOUNT_PLUGIN.json)。
