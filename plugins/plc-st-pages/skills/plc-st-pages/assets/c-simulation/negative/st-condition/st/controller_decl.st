PROGRAM PRG_Original
VAR
	xLegacyTick : BOOL;
	diLegacyCounter : DINT := 5;
	xStart : BOOL; // 启动请求
	xStop : BOOL; // 停止请求
	xReset : BOOL; // 复位请求
	xDone : BOOL; // 抽象外部功能块完成反馈
	xError : BOOL; // 抽象外部功能块故障反馈
	iStep : INT := 0; // 新流程步骤
	diCompletedCount : DINT := 0; // 新流程完成次数
	xExecute : BOOL := FALSE; // 执行命令
	xFault : BOOL := FALSE; // 应用故障锁存
	rtgStart : R_TRIG; // 启动上升沿
	tonWait : TON; // 等待时间
END_VAR
