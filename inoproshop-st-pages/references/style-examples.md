# 命名与布局参考

首版只读参考：用户提供的 `弹簧机_2601012_3_框架.xml`（2026-10-13）。选取 `Main/Unit00/EM02_出簧/prg_EM02_Logic` 的 `ACT1002_凸轮衔接`、`act02_Cyclic`，以及 `EM00_虚主轴/prg_EM00_Logic/act11_Production` 的紧凑布局。样本有通用框架及迁移内容，无法仅凭导出确定每页作者；用户明确选择的约 120 列软换行、新页 Tab、英文新变量中文注释优先。

下面例子只说明命名和排版，不构成弹簧机算法，也不授权运行。实际修改任务须交付完整页面，不以这些片段代替原页。

## 命名与声明

既有项目中可见 `i线号`、`li当前主虚轴周期数`、`rtg凸轮点生成触发`、`ton标志位复位`、`fbFitDiameter` 等。全新声明可写为：

```iecst
PROGRAM prg示例
VAR
	x启动请求		: BOOL;
	i执行步骤		: INT := 0;
	rtg启动			: R_TRIG;
	fTargetPosition	: LREAL; // 目标位置，单位 mm
	xPositionValid	: BOOL;  // 目标位置计算有效
END_VAR
```

这是完整声明区示例。实现区另给代码块，Action 不复制该头部和 `VAR` 区。

中英文可以在同页共存。英文注释集中在新增/修改的声明处；注释说明用途，不只翻译前缀。样本的 `rA : LREAL`、结构数组的 `ar` 前缀等不一致应保留旧名，但不能据此推断其他变量类型。

## 短表达式完整一行

以下索引公式来自 `ACT1002_凸轮衔接`，仅整理少量空格：

```iecst
i索引_当前凸轮 := LIMIT(0, EM2.stSts.i当前生产线号 - 1, 1) * 10 + EM2.stSts.i当前生产弹簧号;
i索引_下个凸轮 := LIMIT(0, EM2.stSts.i下个生产线号 - 1, 1) * 10 + EM2.stSts.i下个生产弹簧号;
```

不要把 `LIMIT`、乘法和加法分别拆成一行。公式中的边界和业务常数只属于原工程。

较长公式可以保留赋值起始与首项，在完整运算项间续行；不要单独拆出外层括号：

```iecst
fResult := (0.000025 * fInput * fInput * fInput * fInput + 0.0012 * fInput * fInput * fInput
	- 0.0345 * fInput * fInput + 1.789 * fInput + 2.5) * fGain + fOffset;
```

这是排版示例，系数不属于本工程的默认算法。

短调用省略未用输出参数，不造空绑定：

```iecst
rtg启动(CLK := x启动请求);
ton等待(IN := x等待条件, PT := T#500MS);
```

这里不规定调用属于哪个状态；实际调用位置由扫描和复位需求决定。

## 长条件与分组

先保留有意义的完整条件，确实过长再沿逻辑边界换行：

```iecst
IF x允许生产 AND x轴已上电 AND NOT x轴故障 AND (i执行步骤 = 10 OR i执行步骤 = 20) THEN
	x允许动作 := TRUE;
END_IF
```

较长的跨模块条件可排成：

```iecst
IF EM2.stSts.x已解耦Flag
	AND EM3.stSts.x已解耦Flag
	AND EM5.stSts.x已解耦Flag THEN
	EM0.stSTS.x允许解耦Flag := FALSE;
END_IF
```

这是格式片段，不代表该操作应该在别的任务中发生。不要为凑列数拆开点号成员、函数名或短乘除项。

## 步骤说明与页面边界

`CASE` 的数值步骤可在标签后就近说明用途，块内采用 Tab 缩进。具体状态值、跳转顺序和停止优先级必须来自本次任务及现有逻辑，不套用示例状态机。

交付页标题放在围栏外，例如：

**对象：Device/Plc Logic/Application/Main/Unit00/EM02_出簧/prg_EM02_Logic/ACT/ACT1002_凸轮衔接｜区域：实现区｜粘贴：全选覆盖**

不要把路径、粘贴步骤或“其它代码保持”塞进源码块。声明不变时可以在块外说明，无需让用户重复粘贴。
