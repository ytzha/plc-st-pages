# 命名与布局参考

1.0的只读风格样本为弹簧机工程的ACT1002_凸轮衔接、act02_Cyclic及act11_Production，只沿用紧凑公式和页面布局。2026-10-21用户最新约定覆盖旧默认：新增变量默认英文、声明加中文注释；控制命令用xCmd，布尔状态用xSts，设定值按真实类型和用途命名。旧中英文名称不批量改动。

下面使用InoProShop/CODESYS分区ST语法示意，其他平台按真实编辑区域调整。例子不是通用设备协议，也未作本次IronPLC运行或目标IDE编译验证；它说明交付与排版，不能代替任务的完整源码和真实协议。

2026-11-01功能块补充：仅沿用[引脚触发时序](fb-pin-semantics.md)，内部结构按功能简洁实现；不默认套用公司模板的方法、状态机或复位框架。只有用户明确要求严格对齐并提供模板时才按完整模板编辑。

## 命名与最简通信示例

仅假定本例已经确认：Stop优先于Run，Stop控制字为2、Run为1、无命令为0；状态bit0反馈运行、bit3反馈故障；设定值两端单位完全相同。实际设备不同或未给这些约定时先核实，不能复制本例常数当成协议。

对象FB_CommMap的完整声明区：

```iecst
FUNCTION_BLOCK FB_CommMap
VAR_INPUT
	xCmdRun			: BOOL; // 运行命令
	xCmdStop		: BOOL; // 停止命令
	uiSetFrequency	: UINT; // 频率设定值，按已确认的同单位接口传递
	wStatusWord		: WORD; // 设备状态字
END_VAR
VAR_OUTPUT
	wControlWord	: WORD; // 命令映射生成的控制字
	uiOutputFrequency : UINT; // 直接传递的频率设定值
	xStsRunning		: BOOL; // 状态bit0，反馈运行
	xStsFault		: BOOL; // 状态bit3，反馈故障
END_VAR
```

同一对象的完整实现区：

```iecst
IF xCmdStop THEN
	wControlWord := 16#0002;
ELSIF xCmdRun THEN
	wControlWord := 16#0001;
ELSE
	wControlWord := 16#0000;
END_IF

uiOutputFrequency := uiSetFrequency;
xStsRunning := (wStatusWord AND 16#0001) <> 0;
xStsFault := (wStatusWord AND 16#0008) <> 0;
```

状态只反馈，没有Enable、就绪门槛、限幅、定时或解锁步骤。Stop优先级及无命令为0是本例明示合约，不是其他任务的强制默认。中文注释解释声明用途，不在每次引用处重复。

分区实现不重复FB头部或VAR；Action新增变量属于父POU。合并源码编辑器应交付完整单块。旧工程名称与缩进保持，只对新增声明应用当前命名默认。

## 流程步编号

需要流程步的新流程按`0、100、200、300`展开，每步就近写中文业务说明；在100和200之间补动作可用150，再插入可用125等尚未占用的编号。编号空隙用于插步，不表示等待时间。局部修改旧流程时保留旧编号及范围外逻辑，不为了套用本布局重新编号，也不给直接映射逻辑增加CASE。

动作触发的保持、完成后撤销及重新触发按入口的“流程步与动作触发”规则和实际FB合约处理；不能为了让每步排版一致，把触发统一改成单扫描脉冲。

## 紧凑表达式

短表达式、短调用尽量一行。约120显示列是软参考，超长时按完整运算项续行，保留优先级，不单独放开括号或结尾括号：

```iecst
lrResult := (0.000025 * lrInput * lrInput * lrInput * lrInput + 0.0012 * lrInput * lrInput * lrInput
	- 0.0345 * lrInput * lrInput + 1.789 * lrInput + 2.5) * lrGain + lrOffset;
```

这里只示意换行，不把系数、LIMIT、滤波、上升沿或等待定时器变成新功能模板；是否需要由本次需求和真实接口决定。

长状态表达式也按完整逻辑项换行，解析结果不自动接入命令条件：

```iecst
xStsAnyActive := ModuleA.xStsActive OR ModuleB.xStsActive OR ModuleC.xStsActive
	OR ModuleD.xStsActive OR ModuleE.xStsActive;
```

## 页面边界

每块之外写“对象：完整工程路径｜区域：声明区/实现区｜粘贴：全选覆盖”。路径以真实工程为准，不把操作说明放入代码。修改实现给完整实现，声明变化给完整声明；没有变化的声明可在块外说明无需改动，不输出省略代码。
