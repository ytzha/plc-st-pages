# IronPLC：直接验证最终 ST

> 当前状态（2026-11-07）：仿真已暂时屏蔽，脚本、样例及以下流程保留。只进行ST静态核对；不刷新/构建工具或执行仿真。以下涉及仿真执行的内容仅在用户明确恢复功能后适用。

## 授权与工具准备

只有用户在当前任务明确要求仿真时，才建立测试工程、编译或运行被测ST。逻辑复杂、需要验证、工具已安装或别的任务授权都不能代替本次要求。不再建立业务C模型、第二份C回读模型，也不自动回退C。未获要求时整页交付ST并做静态核对。

每个新任务更新官方main并记录SHA，同一任务固定具体提交；刷新工具源码本身不运行业务ST：

```text
python scripts/prepare_ironplc.py --task-lock <任务目录>/toolchain.json
```

明确要求仿真后为同一任务构建工具；已有任务锁时不重新切换main：

```text
python scripts/prepare_ironplc.py --task-lock <任务目录>/toolchain.json --build
```

默认工具目录为用户目录下`.codex/tools/ironplc`，可用`PLC_ST_IRONPLC_HOME`或`--home`指定。源码、Rust隔离工具链、缓存和按提交保存的二进制不放入Skill包或机器工程。构建使用官方源码和锁定依赖，保留命令、日志与二进制哈希，不改系统PATH。Rust缺失时先按[官方安装方法](https://rust-lang.github.io/rustup/installation/other.html)准备，不能用旧Release冒充main。目前实际安装/验收平台为Windows x64/MSVC，其他平台不沿用此通过记录。

网络不可用、最新main构建失败或接口变化时保留诊断，继续能完成的ST和静态核对，不静默使用旧版或C。受管源码有改动时不覆盖；准备锁需要核实对应进程，不能删除活锁。

## 开发与验证顺序

1. 明确需求、应保留行为、类型、初始化/复位、任务周期、调用次序和外部合约。范围为改动及影响结果的必要依赖；首版单任务，周期至少1ms且为整数毫秒。真实工程是亚毫秒或关键跨任务时标明未覆盖，不能改周期来凑验证。
2. 先写最终ST。POU原文直接进入编译；最终变量、类型、初值、数组边界、接口及范围外逻辑不因测试改变。预期在查看运行结果前从需求和原行为建立，不能由实际输出反向生成。
3. 独立测试PROGRAM每扫描先设置输入，按真实顺序调用业务，随后读取状态/输出。FB状态跨扫描保留，定时器用虚拟时间，不真实睡眠。每case从初值启动，多次run不是同一VM的连续分段。
4. 外部FB没有可执行ST时，仅依据源码或已确认接口写独立ST替身，明确必要的延迟、完成、错误、取消与复位语义；合约不足的部分不声称验证，不假定动作成功。注入、断言、观察字段只留测试工程，不加PLC引脚、门槛或功能。
5. 审查驱动确实调用本次业务对象，观测值确实取自业务字段，不能在驱动另算业务值冒充结果。`entry_bindings`仅做必要的声明/调用检查；正则、哈希和映射文档不能证明调用可达或语义。
6. 实际执行check→compile→run，逐扫描验证正常、相关边界、重复触发、触发/DONE与原有停止复位。需要时增加长序列，不机械默认随机万次。失败时查看第一处差异和编译诊断；不删失败场景、缩短序列或无依据放宽容差。
7. 最终ST、类型、合约、适配、场景、工具或运行器变化后原结论失效，修正后重测并检查报告时效。编译成功不等于场景通过，IronPLC通过不等于目标IDE、真实PLC或设备验证。

## 页面与 Action 适配

- 完整FB/函数源文件在sources中标为business；每case的独立测试PROGRAM用entry_bindings列出业务POU及实例。
- 分区PROGRAM用program_pages.declaration/body指定；声明含真实PROGRAM头和原VAR块，两页不重复END_PROGRAM。仿真副本拼接：原声明→测试VAR→before输入→原实现→after观察→END_PROGRAM。测试内容不写回交付页。
- actions只展开占独立语句行、无参数、大小写完全匹配的Action调用，保留父作用域、原位置和顺序。Action不能有VAR，不处理表达式内/带参调用、LD/FBD或递归。报告记录原页哈希和展开映射；不能自动重写XML。
- 不支持的厂商语法不能通过静默改名、改类型、改公式、删分支来绕过；FB不能搬到PROGRAM后冒充原FB验证。
- MCP不递归读取FB字段。语法允许时由测试PROGRAM把既有字段读取为标量，不为观测增加业务引脚；关键内部状态不可观察则保留缺口。

参照[标量FB握手](../assets/ironplc/scalar-handshake/simulation.json)、[PROGRAM/Action](../assets/ironplc/program-actions/simulation.json)、[外部反馈替身](../assets/ironplc/program-feedback/simulation.json)。样例中的Reset、Stop、除零处理等只来自各自明确合约，不是给用户程序默认加功能的模板。

## 运行清单

simulation.json的字段：

| 字段 | 作用 |
| --- | --- |
| schema=1、toolchain_lock | 本任务工具提交与构建证明，锁文件位于任务内 |
| dialect | 真实平台方言；CODESYS的//使用相应模式，不改源码避开差异 |
| period_ms、period_basis | 明确周期与依据，不猜默认值 |
| sources、final_st | 业务和依赖的business/contract/adapter角色；最终页必须确实进入编译或Action展开 |
| mapping、contracts | 原页对应、驱动/观测关系与已确认外部合约；纳入时效哈希 |
| cases[].driver | FB/函数的测试PROGRAM，或PROGRAM的declarations/before/after测试页 |
| scans、scan_counter | 实际请求扫描数与仅测试工程的计数变量；逐扫描核对计数和虚拟时间 |
| entry_bindings | FB/函数入口的pou和可选instance，不代替可达性审查 |
| expected | 指定扫描的独立预期值 |
| always | 每扫描检查的不变量，与expected分别验证，不能覆盖 |
| observe | 额外标量观察；观察不等于已建立断言 |
| limits | 只收紧MCP限制，不允许截断后放行 |

浮点容差格式为`{"near":数值,"abs_tol":容差,"basis":"精度依据"}`，不得随失败放宽。空测试、缺业务页、无有效断言、错误类型、缺观测或null观测不能通过。

```text
python scripts/run_ironplc.py <任务目录>/simulation.json --simulation-requested
python scripts/run_ironplc.py --verify <实际生成的report.json>
```

`--simulation-requested`仅在人类于当前任务明确要求后传入，不能由清单或历史推定。运行器通过子进程调用本机ironplcmcp的stdio，不要求常驻服务、联网PLC或手动IDE操作；独立硬超时可终止单扫描死循环，不只依赖轮次间预算。

每次保存独立.runs目录：最终编译输入、原页/合约哈希、适配映射、check/compile/run结果、逐扫描轨迹、工具及运行器哈希、首个差异和耗时。latest-ironplc.json指向实际报告；verify只核对时效，不重新仿真也不证明语义。真实工程材料留本地任务目录，未经明确要求不上传通用仓库。

## 已实际核对的限制

2026-10-25构建main da10a8ff29dc8317981473bf0181a72b08dc48d2。以下来自实际执行，后续更新须重新核对：

- 已运行普通标量FB状态/DONE；PROGRAM内TON/R_TRIG、数组、GVL及函数；分区PROGRAM/Action；PROGRAM调用合约ST替身。
- FB内部TON、数组访问、嵌套FB能check，但compile报P9999。原完整失败样例保留在[sequence](../assets/ironplc/sequence/simulation.json)、[numeric](../assets/ironplc/numeric/simulation.json)、[dependency-feedback](../assets/ironplc/dependency-feedback/simulation.json)，不能用其他通过样例替代它们的结果。
- 中文注释可运行；中文标识符在该main词法失败，不悄悄改名。已有中文变量页面仍交付ST和静态核对，该部分仿真未完成。
- MCP stimuli输入时间表未实现；variables只用于观测；每次run新建VM。字符串/日期/数组/结构体等JSON编码不完整，null不是实际值。多任务轨迹归属不适合作为验证依据。
- 当前运行器每case至多1000扫、60,000ms、64观察变量。1000扫边界已实际运行；必要长序列超界时需另验宿主能力，不静默缩短或分段重启冒充连续执行。

源码依据：[run接口](https://github.com/ironplc/ironplc/blob/da10a8ff29dc8317981473bf0181a72b08dc48d2/compiler/mcp/src/tools/run.rs)、[MCP运行器](https://github.com/ironplc/ironplc/blob/da10a8ff29dc8317981473bf0181a72b08dc48d2/compiler/mcp/src/runner.rs)、[后端聚合限制测试](https://github.com/ironplc/ironplc/blob/da10a8ff29dc8317981473bf0181a72b08dc48d2/compiler/codegen/tests/it/compile_route_lowered_aggregate.rs)。

## 通用验收

```text
python scripts/run_ironplc_acceptance.py --toolchain-lock <本任务toolchain.json> --output <验收目录> --simulation-requested
```

实际运行正常场景、错误条件/Action顺序、空测试、未调用对象、缺观察、截断、过期报告、无授权和单扫描死循环。能力缺口单独列出：runner_gates_passed不等于all_feature_groups_passed，不能用门槛通过掩盖缺少的ST功能。最终结论分清静态核对、IronPLC编译、所列场景通过、依赖替身、目标IDE与真实PLC/设备验证。
