FUNCTION_BLOCK FB_Transfer
VAR_INPUT
	xStart : BOOL; // 启动一次传送
	xStop : BOOL; // 本验收需求明确的停止/取消
END_VAR
VAR_OUTPUT
	xDone : BOOL; // 本次传送完成
	xFailed : BOOL; // 已有外部接口的错误反馈
END_VAR
VAR
	iStep : INT;
	xCmdExecute : BOOL;
	fbDevice : FB_Device;
END_VAR
IF xStop THEN
	xCmdExecute := FALSE;
	iStep := 0;
	xDone := FALSE;
	xFailed := FALSE;
ELSE
	CASE iStep OF
	0:
		IF xStart THEN
			xCmdExecute := TRUE;
			xDone := FALSE;
			xFailed := FALSE;
			iStep := 100;
		END_IF;
	100:
		IF fbDevice.xDone THEN
			xCmdExecute := FALSE;
			xDone := TRUE;
			iStep := 200;
		ELSIF fbDevice.xError THEN
			xCmdExecute := FALSE;
			xFailed := TRUE;
			iStep := 200;
		END_IF;
	200:
		IF NOT xStart THEN
			iStep := 0;
			xDone := FALSE;
			xFailed := FALSE;
		END_IF;
	END_CASE;
END_IF;
fbDevice(xExecute := xCmdExecute);
END_FUNCTION_BLOCK
