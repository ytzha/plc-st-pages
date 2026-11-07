VAR_GLOBAL
	gTestFault : BOOL; // 仅测试工程的故障注入，非业务接口引脚
END_VAR

FUNCTION_BLOCK FB_Device
VAR_INPUT
	xExecute : BOOL;
END_VAR
VAR_OUTPUT
	xDone : BOOL;
	xError : BOOL;
END_VAR
VAR
	iTicks : INT;
END_VAR
IF NOT xExecute THEN
	iTicks := 0;
	xDone := FALSE;
	xError := FALSE;
ELSE
	iTicks := iTicks + 1;
	xError := gTestFault;
	xDone := (iTicks >= 3) AND NOT xError;
END_IF;
END_FUNCTION_BLOCK
