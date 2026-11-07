# PLC-st-pages

按目标PLC平台、软件及库版本编写ST，交付可全选覆盖的完整页面。默认只实现明确需求，保留既有整页、命名、紧凑布局、流程步与DONE规则。

**当前开发版：1.1.7-dev（develop/1.1）。仿真功能暂时屏蔽，所有任务仅交付ST并静态核对。** IronPLC脚本、测试样例与历史C资料均保留；simulation-policy.json的enabled=false，准备、运行及验收入口会在执行前退出。恢复须由用户明确要求。

**已发布的v1.0.0和v1.1.0仍是原快照，本次更新仅发布到develop/1.1，不创建新Release。** [原1.1预发布版](https://github.com/ytzha/plc-st-pages/releases/tag/v1.1.0)仍包含历史C流程，不能当作本次IronPLC开发稿。

## 当前规则

- 每块给完整对象路径、编辑区域和全选覆盖说明；声明/实现按实际编辑器分区，使用iecst。Action变量属于父POU，不用省略代替整页。
- 新变量默认英文、中文声明注释，命令xCmd、状态xSts；旧名和范围外逻辑不改。短公式紧凑排布，新页Tab缩进。
- 新流程默认0、100、200，允许150等中间插步；局部修改保留旧步号。一次性动作正常路径保持触发至本次完成，再撤销并转步；实际调用顺序和重装合约必须正确。
- 不自行增加Enable、许可、保护、故障框架、超时重试、自动初始化/复位、限幅、滤波或解锁。已有接口保留；代码自身仍避免除零、越界、错误位号/类型及同扫描覆盖，未定义的关键处置只确认缺口。
- 工程导出只读，不生成PLCopen XML，不擅自改写LD/FBD，不下载PLC或操作设备。

## 功能块与仿真开关

功能块只沿用触发、保持和完成反馈时序，内部按功能简洁实现。默认不增加Reset引脚或专门复位流程；只有用户明确要求并提供模板时，才严格对齐完整结构。

安装使用本分支顶层的`plc-st-pages/`目录。`plugins/`与`chatgpt/`是独立维护的历史网页包，本次未同步；不要把旧包当作本版安装源。`main`继续保留1.0归档。

暂停配置为`plc-st-pages/simulation-policy.json`。当前不刷新工具源码、不构建、不执行仿真。以下指南及历史实测数据仅供保留查阅，不能当作当前执行结果。

## IronPLC流程（已屏蔽，仅保留说明）

每个新任务刷新官方main并记录具体提交，同一任务固定。没有仿真要求时只刷新工具源码，不编译运行用户ST；有明确要求后再构建并执行。

```text
python plc-st-pages/scripts/prepare_ironplc.py --task-lock <任务目录>/toolchain.json
python plc-st-pages/scripts/prepare_ironplc.py --task-lock <任务目录>/toolchain.json --build
python plc-st-pages/scripts/run_ironplc.py <任务目录>/simulation.json --simulation-requested
python plc-st-pages/scripts/run_ironplc.py --verify <实际report.json>
```

默认个人工具目录为用户目录下.codex/tools/ironplc，可配置PLC_ST_IRONPLC_HOME或--home。工具从官方main构建，二进制按SHA保存；脚本不改系统PATH。当前本机已在Windows x64上构建Rust 1.99.1/MSVC版本，未实测的平台不沿用此结果。

测试覆盖改动及必要依赖。先完成最终ST，再由独立ST测试PROGRAM驱动输入、按原顺序调用、检查逐扫描结果。Action只在测试副本必要展开，不改交付页。外部依赖只按已确认合约写ST替身，不能假定动作成功，也不把故障注入变成PLC引脚。

预期来自需求与应保留行为。异常、空测试、缺业务页、缺观测、截断、错误断言或过期报告不能放行。日志、最终ST哈希、输入与预期、工具/运行器哈希和复跑资料留本地任务目录；不上传用户真实工程。

完整方法与清单字段见[IronPLC指南](plc-st-pages/references/ironplc-simulation.md)，布局见[示例](plc-st-pages/references/style-examples.md)，程序检查见[自查](plc-st-pages/references/plc-review.md)。

## 实测结果与适用范围

2026-10-25实际构建main：da10a8ff29dc8317981473bf0181a72b08dc48d2，编译器版本0.250.0。不是使用旧版Release冒充main。

| 项目 | 结果 |
| --- | --- |
| 标量FB状态、DONE保持/脉冲、重触发、明确Reset | 实际通过 |
| PROGRAM内TON、R_TRIG、数组、GVL、函数与REAL容差 | 实际通过 |
| 分区PROGRAM/独立Action作用域及执行顺序 | 实际通过 |
| PROGRAM调用合约ST替身、延迟完成、故障和停止重启 | 实际通过；不代表真实外部库 |
| 连续1000扫描边界 | 单VM实际通过，未用重启拼接 |
| 以上正例合计 | 10个场景、1064扫描、229个业务断言 |
| 运行器负例与报告门槛 | 18项符合预期，含实际单扫描死循环硬超时 |
| FB内部TON、数组访问、嵌套FB | 当前main的check能过，compile报P9999，仍未验证 |
| 中文标识符 | 当前main词法检查失败；中文注释可用，不静默改名 |
| 真实机器工程、目标IDE编译、PLC及设备 | 本次未执行 |

最后四类能力探针的未通过结果与正常结果一起保留；运行器门槛通过不等于所有ST功能通过。当前main不适合作为汇川常见FB工程的无条件仿真替代。对已覆盖的ST子集，自动编译/运行很方便；不能为了过测把FB搬到PROGRAM或改业务来掩盖缺口。

现成MCP暂不提供输入时间表注入、任意FB字段递归观测或完整复杂对象JSON编码。首版单任务、整数毫秒周期，每case最多1000扫/60秒/64观测变量；不足时明确标注，不回退C或旧工具。后续每次更新main须重新核对能力。

## 复跑通用验收（当前已屏蔽）

当前任务明确要求仿真后：

```text
python plc-st-pages/scripts/run_ironplc_acceptance.py --toolchain-lock <本任务toolchain.json> --output <本地验收目录> --simulation-requested
```

acceptance.json分别记录runner_gates_passed、supported_feature_tests_passed和all_feature_groups_passed。它不会把原FB失败样例换成PROGRAM后声称全部通过。

## 安装与网页状态

把当前开发源中的plc-st-pages目录安装到个人Codex skills目录。工具需要单独构建，Skill文件存在不代表后端已运行。旧C流程已退出活动使用，仓库保留原文件且脚本入口一并屏蔽，v1.0.0/v1.1.0归档不变。

ChatGPT网页插件仍保留此前版本，网页兼容包也未重建。用户明确要求同步后，再按[环境边界](plc-st-pages/references/web-execution.md)检查能力并更新；不能声称本地工具已经让网页获得电脑访问权限。原[个人插件](https://chatgpt.com/plugins/plugins_6ad4c233acac8191a1737ccf8e09f838)不因本次本地修改自动变化。

本次更新develop/1.1，不创建Release、不上传真实工程。后续以目标IDE编译和实际使用反馈继续调整。
