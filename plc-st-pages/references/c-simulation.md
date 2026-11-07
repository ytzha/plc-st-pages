# C 仿真与 ST 回读

> 历史C仿真资料保留，已退出活动流程；当前全部仿真入口暂时屏蔽。不得据此建立或运行C业务模型。

内容：模型合约、主模型验证、独立回读、运行器、复跑与验收。

## 当前任务授权门槛

默认不进行C仿真。只有用户在当前任务明确要求C仿真时，才可编写、编译或运行C仿真模型。逻辑复杂、此前Skill版本建议仿真、需要验证代码、工具已准备好或其他任务曾授权，都不能代替当前任务授权。未获授权时，不使用本指南建立C模型或独立ST回读模型；按用户需求完成ST并做静态核对，说明检查范围，并明确C仿真、IDE编译和PLC验证未执行。

用户在当前任务明确要求C仿真后，才继续阅读并执行本指南的建模和验证流程；授权仅覆盖该任务中明确的范围。

这是任务专用C建模流程，不是通用ST到C转换器。首个实际验证后端为Windows x64 MSVC C17；别的平台没有被自动认定为已验证后端。

网页或执行工具变化时，先按 [网页与执行环境](web-execution.md) 核实能力。没有编译工具、可写任务目录、完整资源或真正独立上下文，就记录准确的未完成阶段；不降低本页门槛，不把Python替代模型或同一会话自审记为已完成C仿真及独立回读。

## 模型合约与范围

每任务保留一份合约及变量对应表，确认：

- 目标PLC、软件/库版本；单任务周期与扫描调用次序；输入采样/输出更新的位置。
- 完整输入、输出、关键状态、初值、首次扫描、冷/暖启动、RETAIN及Reset行为。初始化函数不等于业务复位，不在每扫描重新初始化FB。
- 类型宽度、有无符号、REAL/LREAL精度及舍入点、单位、转换/截断、溢出和除零处理；不直接用宿主PC默认提升、带符号溢出或强转替代PLC语义。
- 布尔操作数是否全部求值、是否短路；有副作用的调用先按目标顺序单独执行，不直接套C的短路或未规定参数求值顺序。
- 数组实际上下界、多维索引、0/1映射、循环端点及指针有效范围/生命周期；确认合法输入保证。允许输入可导致除零、越界或无效访问而处置未定义时，只补齐该输入合约，不为模型擅自添加拒绝、归零、报警、截断或限幅行为。
- 外部FB的触发、参数采样、周期调用、Busy/Done/Error、取消、Reset和重新触发；区分程序发出的命令、模型生成的反馈和真实硬件。
- 允许改变的需求；需要保留的原行为与观察点。关键未知项写入critical_unknowns并先补齐。

模型覆盖改动及影响结果的依赖，不必复刻完整PLC工程。跨任务共享、抢占、HMI异步更新若影响结果，需要明确调度/采样模型；首版single_cyclic运行器不声称验证这些行为。

## PLC实现与验证设施的边界

- PLC运行代码按Skill入口的“最小必要功能与接口”和“程序正确性与附加保护”实现。列出状态和合约是描述已有/明确要求的行为，不授权新增引脚、运行门槛、保护或联锁。模型与断言不得偷偷加入与最终PLC不同的限幅、故障拦截或初始化，使错误实现虚假通过。
- 故障、停止/复位、重启等场景只检验已要求或原有语义，不给PLC附加保护、恢复、故障锁存或启动流程。简单通信应验证状态变化不擅自影响CMD、设定值直接传递、持续命令和同时命令按已确认合约生效。
- 日志、故障注入、可控延迟、扫描观察字段和运行开关放在本地C模型/driver中，不为满足运行器记录要求改变PLC公开接口。原有实际编译运行、独立ST回读和逐扫描比较门槛不降低。
- 对本次实现的FB若采用触发输入和DONE输出，扫描模型默认遵守此DONE时序：完成所在扫描触发为TRUE时DONE保持TRUE，直到触发为FALSE；触发变FALSE时DONE同扫描变FALSE。完成所在扫描触发已为FALSE时DONE只保持一个扫描周期，之后不因触发变化延长。此时序不推断触发会不会取消进行中的操作。外部库FB按已确认的目标版本合约建模；逐扫描对比需包含DONE与触发输入，不能把这项语义扩展成新PLC引脚或其他运行门槛。

## C17 模板与扫描语义

可参考 [通用样例](../assets/c-simulation/example/) 的验证文件结构，并将 [psim.h](../assets/c-simulation/psim.h) 放入独立任务目录。样例中的状态机、限幅和故障处理只属于固定验收合约，不作为用户PLC功能默认；不要复制其中业务行为作为新程序起点。样例本身是可运行C17模板；真实任务须重新建立类型、合约、场景及断言，不能沿用样例常数或证明文件。它的ST是合约级逻辑快照，FC_Finite_Real等名称是样例合约，不代表目标PLC具有该接口。

- 每任务有init和step，PROGRAM/FB的持久状态放结构体中；临时变量按目标生命周期处理。一轮step对应一次PLC扫描。
- 顺序固定为注入输入快照 → 源程序顺序调用/计算 → 记录状态、输出及调用序列 → 推进虚拟微秒时钟。启动/复位方式按真实工程执行。
- 不用真实睡眠模拟轴或传感器。反馈由已确认的延迟/故障/取消合约和输入场景产生。多个模型消费同一输入；随机反馈不得分别取种子，也不得以回读模型反馈替换主模型结果。
- 通用辅助包含时钟、R_TRIG、TON、调用观测、受检int32算术、索引、binary32运算、浮点比较、固定种子随机及不可被NDEBUG删掉的断言。将模板psim_runtime.c一并编译，它只定义调用日志指针。每模型step前后使用psim_calls_begin/end，日志按实际辅助调用记录名称、参数和微秒时间，逐扫描作精确文本比较；溢出必须令测试失败。其他外部FB在各自合约模拟器中加入同样的实际调用记录。辅助合约需与目标FB核实；TIME存储格式没有被仿造成厂商布局。
- R_TRIG和TON只在实际调用时更新；漏调用不会自动清零。TON false复位，第一次true记录时间，ET限于PT，PT=0立即Q；这些是本辅助的明确合约，不能覆盖目标库的不同约定。

## 主模型先行

修改已有功能时，baseline独立从完整原逻辑建立；只对未授权改变的观察点做回归。新增对象且无旧行为时可显式baseline_required=false，并说明依据。

先写需求预期、定向输入和不变量，再实现new模型。预期不能调用被测new模型产生。覆盖相关的正常与边界场景，以及需求/旧逻辑已有的故障、停止/复位、重启语义；没有这些功能时不为覆盖测试而创造它们。有异步反馈合约时，未完成不得提前复用结果或递增索引；直接映射功能不额外增加等待阶段。随机长序列只补充覆盖，默认种子1、10,000扫描，不替代定向场景。

在本地任务目录保存原逻辑参考、new/baseline C、场景、合约、对应表、断言driver及运行记录。运行器先执行primary；只有实际通过才生成最终完整ST快照。

## 独立回读与材料边界

使用一个实际独立上下文，例如无父历史的子代理。只给最终ST、类型/接口、输入场景、经审查的通用运行时辅助；不给new/baseline C、driver、预期表、结果或旧实现。读者按最终ST忠实建立readback C，即使ST与需求描述冲突，也先保留冲突以让对比检出。

公共材料中的头文件只能提供类型/签名和明确的通用语义组件，不能隐藏已通过的业务实现。业务实现头文件/原页登记为private_support_files。运行器拒绝回读引用未批准材料、主/旧/driver实现及任务外非工具链依赖；但文件名或证明JSON无法机械证明材料语义独立，须核对实际工具上下文及材料内容，不伪造context_id。

记录readback-proof.json：method为independent_context、实际context_id、实际source_materials列表、材料/最终ST/readback源码各自SHA-256，以及当前primary报告SHA-256。列表必须恰好为final_st与readback_materials，不把仅在清单里出现的原页算作已阅读。模板中fixture-provenance只记录这组通用样例曾实际独立回读的事实；验收脚本只允许在输入字节完全相同时复用，不声称每次复跑又产生了新独立模型。真实任务或修改后的ST不能套用此证明。

最终运行以相同输入比较每一扫描的关键状态、输出、FB记忆与调用次序；断言driver还要验证数值函数的返回值/有效性。调用日志需要体现参数、调用/复位次数与先后，按本次接口确定观察点；单看最后结果不够。失败先定位首次不同扫描、时间、字段及输入，再修复并全量重测，不删除失败输入、缩短长序列或凭空增大容差。

## 清单与运行器

任务根目录simulation.json使用schema_version=1，完整范例见 [样例清单](../assets/c-simulation/example/simulation.json)：

- profile明确target/software/task_model=single_cyclic/cycle_us/type_semantics/fb_contracts；critical_unknowns必须显式列表且为空才能运行。
- primary_sources和baseline_sources为C文件；baseline_required明确true/false；support_files和scenario_files登记所有依赖。private_support_files标记不向回读提供的原页/实现材料。
- readback_sources为独立C文件；final_st为最终.st/.scl/.txt页面快照，不能混入C或原实现。readback_materials只列获批准的类型/合约/通用辅助/输入，readback_proof指定证明文件。
- required_cases明确必需场景，scan_cases列周期场景，long_case指定长序列；seed与long_scans可按任务有依据调整。
- trace_inputs列输入CSV列；scan_regressions、scan_comparisons分别列expected/actual列与integer、float或text类型。float必须给有限非负abs_tol/rel_tol及tolerance_basis。状态、索引、布尔及调用序列文本默认精确比较。

用实际Python和Skill路径运行（以下TASK_DIR和SKILL_DIR换成真实路径）：

```powershell
python "SKILL_DIR/scripts/run_c_simulation.py" "TASK_DIR" --phase primary
# 主模型通过，生成ST并完成真正独立回读及证明后：
python "SKILL_DIR/scripts/run_c_simulation.py" "TASK_DIR" --phase final
# 交付前，用latest-final.json内的report相对路径检查：
python "SKILL_DIR/scripts/run_c_simulation.py" "TASK_DIR" --check-report "TASK_DIR/.runs/RUN/report.json"
```

运行器由vswhere定位MSVC，子进程加载vcvars64，不改变系统或父进程环境；也可传--vcvars准确路径。编译选项为/TC /std:c17 /utf-8 /W4 /WX /Od /fp:strict，子进程不继承CL/_CL_隐含选项。默认编译60秒、运行30秒，--compile-timeout和--run-timeout可配置有限正值。超时只终止本次子进程树。

每个C程序须恰好输出一条PSIM_RESULT JSON；本辅助生成checks/failures/scans、分场景计数、regression/comparison_checks、种子、长序列扫描数和首次失败。PSIM_TRACE是CSV：首行唯一列名，此后每扫描一行，必须包含case/scan/time_us、输入及比较列。运行器独立核对行数、连续扫描/周期、所有周期场景覆盖及逐行字段，不能用表头或只比末轮通过。断言计数还须覆盖全部扫描。

编译器/sourceDependencies输出实际含嵌套include的清单：任务内所有包含文件均须登记并哈希；.runs不能作为源码；非工具链的任务外依赖须先复制入任务登记。工具链头文件单独记录哈希。空/缺场景、缺模型/接口、编译警告/错误、运行非零、崩溃、超时、缺轨迹、未知关键合约、旧证明或报告均不放行。

## 记录、交付与验收

.runs每次生成独立目录，保留构建/运行日志、依赖清单、trace.csv、report.json和summary.md；latest-primary/final只是报告定位指针，不等于通过结论。报告记录源码/运行器/最终ST/回读模型/合约哈希、平台假设、周期、种子、场景及断言数、失败位置、超时参数和复跑命令。交付前--check-report确认文件仍一致；最终ST或其他验证输入修改后旧结论失效。

回复先给完整ST页面，再用一句话说明C模型与ST回读对比结果、关键模型边界，附本地任务/报告链接。目标IDE编译、真实PLC时序、外部库及机器行为尚未执行时分别说明。PC仿真不证明PLC最坏执行时间或硬件安全功能，不自动下载/操作设备。

通用验收：

```powershell
python "SKILL_DIR/scripts/run_acceptance.py" --output "LOCAL_ACCEPTANCE_DIR"
```

它实际编译运行正例及数值/数组、原行为回归、10,000扫描，然后让独立回读的错误ST条件定位首次差异；再验证空测试、缺接口、构建失败、崩溃/超时、缺回读/证明、旧报告、表头轨迹、末轮比较及未登记依赖等拒绝门槛。每次新建隔离目录，保留失败证据；不删除既有资料。通用样例通过后仍要取得用户完整实际页面进行首次试用。

依据：[MSVC C17模式](https://learn.microsoft.com/en-us/cpp/build/reference/std-specify-language-standard-version?view=msvc-170)、[浮点严格模式](https://learn.microsoft.com/en-us/cpp/build/reference/fp-specify-floating-point-behavior?view=msvc-170)、[编译依赖清单](https://learn.microsoft.com/en-us/cpp/build/reference/sourcedependencies?view=msvc-170)、[CODESYS目标相关运算](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_struct_reference_operators.html)。这些资料解释工具及一种PLC平台机制，不替代用户目标版本/库合约。
