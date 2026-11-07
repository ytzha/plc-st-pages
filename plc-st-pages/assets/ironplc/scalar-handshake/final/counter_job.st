FUNCTION_BLOCK FB_CountJob
VAR_INPUT
	xExecute : BOOL; // 启动；本例明确要求中途释放不取消
	xReset : BOOL; // 本例明确要求的复位
	iValue : INT; // 启动时锁定的值
END_VAR
VAR_OUTPUT
	xDone : BOOL;
	iResult : INT;
END_VAR
VAR
	iStep : INT;
	iCount : INT;
	iLatched : INT;
	xHeldDone : BOOL;
END_VAR
IF xReset THEN
	iStep := 0;
	iCount := 0;
	iResult := 0;
	xDone := FALSE;
	xHeldDone := FALSE;
ELSE
	CASE iStep OF
	0:
		xDone := FALSE;
		IF xExecute THEN
			iLatched := iValue;
			iCount := 0;
			iStep := 100;
		END_IF;
	100:
		iCount := iCount + 1;
		IF iCount = 3 THEN
			iResult := iLatched;
			xDone := TRUE;
			xHeldDone := xExecute;
			iStep := 200;
		END_IF;
	200:
		IF xHeldDone THEN
			xDone := xExecute;
		ELSE
			xDone := FALSE;
		END_IF;
		IF NOT xExecute THEN
			iStep := 0;
		END_IF;
	END_CASE;
END_IF;
END_FUNCTION_BLOCK
